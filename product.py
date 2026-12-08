PRODUCT = {'slug': 'cert-expiry-ledger',
 'name': 'Cert Expiry Ledger',
 'pitch_ar': 'لمشغّل الخدمات اللي يتابع جرد شهادات: يفرز الشهادات المنتهية والقريبة من الانتهاء '
             'بدون فتح اتصالات TLS.',
 'mission_ar': 'عندك نافذة صيانة واحدة وشهادتان في الجرد. حدّد ما يحتاج تصعيد اليوم وما يكفي '
               'إدخاله في جدول التجديد.',
 'interpret_ar': 'الشهادة 1 منتهية، والشهادة 2 ضمن مهلة تحذير 30 يوماً. الحالة منقولة عن سجل الجرد '
                 'وليست نتيجة فحص الطرف الحي.',
 'next_ar': 'تحقق من الخدمة المرتبطة بالشهادة 1 وجدول استبدالها أو تحديث الجرد إذا سبق الاستبدال.',
 'limit_ar': 'يدقق التواريخ المُدخلة فقط؛ لا يتحقق من التوقيع أو السلسلة أو حالة الإلغاء ولا يكتشف '
             'ما ينشره الخادم فعلياً.',
 'target': 'high',
 'group': 'operations',
 'group_ar': 'تشغيل واستجابة أمنية',
 'format_ar': 'JSON: as_of، warn_days اختياري، certificates (not_before اختياري، not_after).',
 'example': 'examples/certs.json',
 'command': 'cert-inventory',
 'view_title': 'أولوية تجديد الشهادات',
 'view_metrics': [['certificates', 'شهادات بالجرد'],
                  ['status_counts.expired', 'منتهية'],
                  ['status_counts.near_expiry', 'قريبة على الانتهاء'],
                  ['warn_days', 'عتبة التنبيه بالأيام']]}
