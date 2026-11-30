import time
from django.core.management.base import BaseCommand
from core.models import Profile
from core.tg import tg, norm

class Command(BaseCommand):
    help = 'EcoLife Telegram bot (shaxsni tasdiqlash)'
    def handle(self, *a, **k):
        self.stdout.write('Bot ishlayapti...'); off = 0
        while True:
            r = tg('getUpdates', offset=off, timeout=25)
            if 'result' not in r: time.sleep(3); continue
            for u in r['result']:
                off = u['update_id'] + 1
                try:
                    if 'message' in u: self.msg(u['message'])
                except Exception as e: self.stderr.write(str(e))
    def msg(self, m):
        cid, t = m['chat']['id'], m.get('text', '')
        if t.startswith('/start'):
            tok = t[6:].strip(); p = Profile.objects.filter(token=tok, verified=False).first() if tok else None
            if not p: return tg('sendMessage', chat_id=cid, text='Avval EcoLife saytida ro‘yxatdan o‘ting va saytdagi havola orqali kiring.')
            p.chat_id = cid; p.save()
            tg('sendMessage', chat_id=cid, text=f'Salom, {p.user.first_name}! Shaxsingizni tasdiqlash uchun tugma orqali telefon raqamingizni yuboring.',
               reply_markup={'keyboard': [[{'text': '📱 Raqamni yuborish', 'request_contact': True}]], 'resize_keyboard': True, 'one_time_keyboard': True})
        elif 'contact' in m:
            ct = m['contact']; p = Profile.objects.filter(chat_id=cid, verified=False).first()
            if p and ct.get('user_id') == m['from']['id'] and norm(ct.get('phone_number')) == p.phone:
                p.verified = True; p.token = ''; p.save(); p.user.is_active = True; p.user.save()
                tg('sendMessage', chat_id=cid, text='✅ Shaxsingiz tasdiqlandi! Saytga qaytib, raqamingiz bilan kiring.', reply_markup={'remove_keyboard': True})
            else: tg('sendMessage', chat_id=cid, text='❌ Yuborilgan raqam ro‘yxatdagi raqamga mos kelmadi yoki bu sizning raqamingiz emas.')
