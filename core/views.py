import hashlib, secrets
from datetime import date, timedelta
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Sum
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import Profile, LoginCode, Record, DailyChallenge
from .tg import norm, tg, bot_name

QUOTES = ['Kichik odatlar, buyuk kelajakni yaratadi.', 'Suvni asrash — kelajakni asrash.', 'Har bir tejangan kilovatt — tabiat uchun bir qadam.',
          'Toza muhit bugungi tanlovlardan boshlanadi.', 'Yer bizga meros emas, kelajak avloddan olingan omonat.']
CHALLENGES = [('Plastiksiz kun', 'Bir martalik plastik butilkadan foydalanmang.', 20), ('Chiroqni tejang', 'Keraksiz chiroqlarni o‘chiring.', 15),
              ('Suvni asrang', 'Tish yuvishda kranni ochiq qoldirmang.', 20), ('Chiqindini saralang', 'Qog‘oz, plastik va boshqa chiqindilarni ajrating.', 25),
              ('Qog‘ozni tejang', 'Keraksiz qog‘oz sarfini kamaytiring.', 15), ('Yashil transport', 'Imkon bo‘lsa piyoda yoki jamoat transportini tanlang.', 25)]
sha = lambda x: hashlib.sha256(x.encode()).hexdigest()

def home(request):
    return render(request, 'core/index.html', {'quote': QUOTES[date.today().toordinal() % 5]})

def register(request):
    ctx = {'mode': 'register'}
    if request.method == 'POST':
        f, l, ph = request.POST.get('f', '').strip(), request.POST.get('l', '').strip(), norm(request.POST.get('phone'))
        p = Profile.objects.filter(phone=ph).first()
        if len(f) < 2 or len(l) < 2 or not ph: ctx['error'] = 'Ism, familiya va to‘g‘ri telefon raqam kiriting.'
        elif not bot_name(): ctx['error'] = 'Telegram bot sozlanmagan (bot_token.txt).'
        elif p and p.verified: ctx['error'] = 'Bu raqam allaqachon ro‘yxatdan o‘tgan. Kirish bo‘limidan foydalaning.'
        else:
            if p: u = p.user; u.first_name, u.last_name = f, l; u.save()
            else:
                u = User.objects.create(username=ph, first_name=f, last_name=l, is_active=False); u.set_unusable_password(); u.save()
                p = Profile(user=u, phone=ph)
            p.token = secrets.token_urlsafe(12); p.save(); request.session['pending'] = ph
            return redirect('verify')
    return render(request, 'core/auth.html', ctx)

def verify(request):
    p = Profile.objects.filter(phone=request.session.get('pending', '')).first()
    if not p: return redirect('register')
    return render(request, 'core/verify.html', {'link': f'https://t.me/{bot_name()}?start={p.token}', 'verified': p.verified})

def verify_status(request):
    return JsonResponse({'ok': Profile.objects.filter(phone=request.session.get('pending', ''), verified=True).exists()})

def login_view(request):
    ctx = {'mode': 'login'}
    if request.method == 'POST':
        ph = norm(request.POST.get('phone')); p = Profile.objects.filter(phone=ph, verified=True).first()
        lc = p.logincode_set.order_by('-created').first() if p else None; now = timezone.now()
        if request.POST.get('step') == 'phone':
            if not p: ctx['error'] = 'Bu raqam ro‘yxatdan o‘tmagan yoki Telegram orqali tasdiqlanmagan.'
            elif lc and (now - lc.created).total_seconds() < 30: ctx['error'] = 'Yangi kodni 30 soniyadan keyin so‘rang.'
            else:
                code = f'{secrets.randbelow(10**6):06d}'; LoginCode.objects.create(profile=p, code_hash=sha(code))
                tg('sendMessage', chat_id=p.chat_id, text=f'🌿 EcoLife kirish kodi: {code}\nKod 5 daqiqa amal qiladi. Hech kimga bermang.')
                ctx = {'mode': 'code', 'phone': ph}
        elif not lc or (now - lc.created).total_seconds() > 300 or lc.attempts >= 5: ctx['error'] = 'Kod eskirgan. Yangi kod so‘rang.'
        else:
            lc.attempts += 1; lc.save()
            if secrets.compare_digest(lc.code_hash, sha(request.POST.get('code', '').strip())):
                lc.delete(); login(request, p.user); return redirect('dashboard')
            ctx = {'mode': 'code', 'phone': ph, 'error': 'Kod noto‘g‘ri.'}
    return render(request, 'core/auth.html', ctx)

def logout_view(request):
    logout(request); return redirect('home')

def totals(u, **flt):
    return Record.objects.filter(user=u, **flt).aggregate(w=Sum('water', default=0), e=Sum('electricity', default=0), a=Sum('waste', default=0))

@login_required
def dashboard(request):
    u = request.user; today = timezone.localdate(); t = totals(u, created__date=today); w, e, a = t['w'], t['e'], t['a']
    s = 100 - (min(35, (w - 50) * .5) if w > 50 else 0) - (min(35, (e - 6) * 6) if e > 6 else 0) - (min(30, (a - 1) * 12) if a > 1 else 0)
    days = {r.date() for r in Record.objects.filter(user=u).values_list('created', flat=True)}
    d = today if today in days else today - timedelta(days=1); streak = 0
    while d in days: streak += 1; d -= timedelta(days=1)
    dc, _ = DailyChallenge.objects.get_or_create(user=u, day=today, defaults={'idx': today.toordinal() % 6})
    return render(request, 'core/dashboard.html', {
        'w': w, 'e': e, 'a': a, 'trees': a / 10, 'score': int(max(0, min(100, round(s)))), 'streak': streak, 'points': u.profile.points,
        'ch': CHALLENGES[dc.idx], 'done': dc.done, 'recent': Record.objects.filter(user=u).order_by('-created')[:5],
        'week': [{'d': (today - timedelta(days=i)).strftime('%d'), 'on': (today - timedelta(days=i)) in days} for i in range(6, -1, -1)],
        'wok': w <= 50, 'eok': e <= 6, 'aok': a <= 1, 'date': today, 'quote': QUOTES[today.toordinal() % 5]})

@login_required
def monitoring(request):
    if request.method == 'POST':
        try:
            v = [max(0.0, float(request.POST.get(k) or 0)) for k in ('water', 'electricity', 'waste')]
            Record.objects.create(user=request.user, water=v[0], electricity=v[1], waste=v[2], note=request.POST.get('note', '')[:200])
        except ValueError: pass
        return redirect('monitoring')
    return render(request, 'core/monitoring.html', {'rows': Record.objects.filter(user=request.user).order_by('-created')[:30]})

@login_required
@require_POST
def challenge_done(request):
    dc = DailyChallenge.objects.filter(user=request.user, day=timezone.localdate(), done=False).first()
    if dc:
        dc.done = True; dc.save(); p = request.user.profile; p.points += CHALLENGES[dc.idx][2]; p.save()
    return redirect('dashboard')

@login_required
def module_view(request, num):
    if not 1 <= num <= 30:
        from django.http import Http404
        raise Http404
    t = totals(request.user)
    rows = Record.objects.filter(user=request.user).order_by('-created')
    from .context import N
    return render(request, 'core/module.html', {
        'title': N[num-1][0], 'num': num, 't': t, 'rows': rows,
        'points': request.user.profile.points,
        'quote': QUOTES[timezone.localdate().toordinal() % 5],
    })
