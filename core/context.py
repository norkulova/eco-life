N = [('🏠 1. Bosh sahifa', 'dashboard'), ('💧 2. Monitoring', 'monitoring'), ('📊 3. Hisobotlar', 'module'), ('🎯 4. Challenge', 'dashboard'), ('🤖 5. Eco AI', 'module'), ('🏆 6. EcoBall', 'module'),
     ('💰 7. Tejamkorlik', 'module'), ('👨‍👩‍👧 8. Oila', 'module'), ('🌳 9. Eco Impact', 'module'), ('🚨 10. Eco Alert', 'module'), ('📅 11. Eco Calendar', 'module'), ('🔥 12. Streak', 'module'), ('🏅 13. Yutuqlar', 'module'),
     ('🌍 14. Impact+', 'module'), ('🏆 15. Reyting', 'module'), ('💡 16. Eco Tips', 'module'), ('🧾 17. Eksport', 'module'), ('🎯 18. Maqsadlar', 'module'), ('🔔 19. Eslatmalar', 'module'), ('📈 20. Shaxsiy statistika', 'module'),
     ('🧠 21. Smart Prediction', 'module'), ('🌤 22. Bugungi Eco Plan', 'module'), ('🎮 23. Gamification', 'module'), ('🏆 24. Haftalik missiya', 'module'), ('👨‍👩‍👧 25. Oila Challenge', 'module'), ('🗺 26. Eco Map', 'module'),
     ('📷 27. Chiqindi AI', 'module'), ('🌳 28. Eco Tree', 'module'), ('🛡 29. Privacy Center', 'module'), ('📄 30. Eco Report', 'module')]
def modules(request): return {'modules': [{'t': t, 'url': u} for t, u in N]}
