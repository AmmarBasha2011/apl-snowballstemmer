"""مولّد تلقائياً — مكتبة snowballstemmer لـ APL.

جذّاع Snowball.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snowballstemmer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNOWBALLSTEMMER_FUNCS = {
    "سنوبول_ارابيك_ستيمير_ارابيك_ستيمير": "snowballstemmer.arabic_stemmer.ArabicStemmer",
    "سنوبول_ارابيك_ستيمير_لاب_0": "snowballstemmer.arabic_stemmer.lab0",
    "سنوبول_ارابيك_ستيمير_لاب_1": "snowballstemmer.arabic_stemmer.lab1",
    "سنوبول_ارابيك_ستيمير_لاب_2": "snowballstemmer.arabic_stemmer.lab2",
    "سنوبول_ارابيك_ستيمير_لاب_3": "snowballstemmer.arabic_stemmer.lab3",
    "سنوبول_ارابيك_ستيمير_لاب_4": "snowballstemmer.arabic_stemmer.lab4",
    "سنوبول_ارمينيان_ستيمير_ارمينيان_ستيمير": "snowballstemmer.armenian_stemmer.ArmenianStemmer",
    "سنوبول_ارمينيان_ستيمير_لاب_0": "snowballstemmer.armenian_stemmer.lab0",
    "سنوبول_ارمينيان_ستيمير_لاب_1": "snowballstemmer.armenian_stemmer.lab1",
    "سنوبول_الجوريثمس": "snowballstemmer.algorithms",
    "سنوبول_امونج_امونج": "snowballstemmer.among.Among",
    "سنوبول_باسكوي_ستيمير_باسكوي_ستيمير": "snowballstemmer.basque_stemmer.BasqueStemmer",
    "سنوبول_باسكوي_ستيمير_لاب_0": "snowballstemmer.basque_stemmer.lab0",
    "سنوبول_باسكوي_ستيمير_لاب_1": "snowballstemmer.basque_stemmer.lab1",
    "سنوبول_باسكوي_ستيمير_لاب_2": "snowballstemmer.basque_stemmer.lab2",
    "سنوبول_باسكوي_ستيمير_لاب_3": "snowballstemmer.basque_stemmer.lab3",
    "سنوبول_باسيستيمير_أساس_ستيمير": "snowballstemmer.basestemmer.BaseStemmer",
    "سنوبول_باسيستيمير_أساس_ستيمير_أدرج": "snowballstemmer.basestemmer.BaseStemmer.insert",
    "سنوبول_باسيستيمير_أساس_ستيمير_اسيجن_إلى": "snowballstemmer.basestemmer.BaseStemmer.assign_to",
    "سنوبول_باسيستيمير_أساس_ستيمير_انسخ_فروم": "snowballstemmer.basestemmer.BaseStemmer.copy_from",
    "سنوبول_باسيستيمير_أساس_ستيمير_اوت_جراوبينج": "snowballstemmer.basestemmer.BaseStemmer.out_grouping",
    "سنوبول_باسيستيمير_أساس_ستيمير_اوت_جراوبينج_ب": "snowballstemmer.basestemmer.BaseStemmer.out_grouping_b",
    "سنوبول_باسيستيمير_أساس_ستيمير_جد_امونج": "snowballstemmer.basestemmer.BaseStemmer.find_among",
    "سنوبول_باسيستيمير_أساس_ستيمير_جد_امونج_ب": "snowballstemmer.basestemmer.BaseStemmer.find_among_b",
    "سنوبول_باسيستيمير_أساس_ستيمير_جلب_كورينت": "snowballstemmer.basestemmer.BaseStemmer.get_current",
    "سنوبول_باسيستيمير_أساس_ستيمير_جو_اوت_جراوبينج": "snowballstemmer.basestemmer.BaseStemmer.go_out_grouping",
    "سنوبول_باسيستيمير_أساس_ستيمير_جو_اوت_جراوبينج_ب": "snowballstemmer.basestemmer.BaseStemmer.go_out_grouping_b",
    "سنوبول_باسيستيمير_أساس_ستيمير_جو_ين_جراوبينج": "snowballstemmer.basestemmer.BaseStemmer.go_in_grouping",
    "سنوبول_باسيستيمير_أساس_ستيمير_جو_ين_جراوبينج_ب": "snowballstemmer.basestemmer.BaseStemmer.go_in_grouping_b",
    "سنوبول_باسيستيمير_أساس_ستيمير_ريبلاك_س": "snowballstemmer.basestemmer.BaseStemmer.replace_s",
    "سنوبول_باسيستيمير_أساس_ستيمير_ستيم_كلمات": "snowballstemmer.basestemmer.BaseStemmer.stemWords",
    "سنوبول_باسيستيمير_أساس_ستيمير_ستيم_كلمة": "snowballstemmer.basestemmer.BaseStemmer.stemWord",
    "سنوبول_باسيستيمير_أساس_ستيمير_شريحة_إلى": "snowballstemmer.basestemmer.BaseStemmer.slice_to",
    "سنوبول_باسيستيمير_أساس_ستيمير_شريحة_ديل": "snowballstemmer.basestemmer.BaseStemmer.slice_del",
    "سنوبول_باسيستيمير_أساس_ستيمير_شريحة_فروم": "snowballstemmer.basestemmer.BaseStemmer.slice_from",
    "سنوبول_باسيستيمير_أساس_ستيمير_ضبط_كورينت": "snowballstemmer.basestemmer.BaseStemmer.set_current",
    "سنوبول_باسيستيمير_أساس_ستيمير_يق_س": "snowballstemmer.basestemmer.BaseStemmer.eq_s",
    "سنوبول_باسيستيمير_أساس_ستيمير_يق_س_ب": "snowballstemmer.basestemmer.BaseStemmer.eq_s_b",
    "سنوبول_باسيستيمير_أساس_ستيمير_ين_جراوبينج": "snowballstemmer.basestemmer.BaseStemmer.in_grouping",
    "سنوبول_باسيستيمير_أساس_ستيمير_ين_جراوبينج_ب": "snowballstemmer.basestemmer.BaseStemmer.in_grouping_b",
    "سنوبول_بورتوجويس_ستيمير_بورتوجويس_ستيمير": "snowballstemmer.portuguese_stemmer.PortugueseStemmer",
    "سنوبول_بورتوجويس_ستيمير_لاب_0": "snowballstemmer.portuguese_stemmer.lab0",
    "سنوبول_بورتوجويس_ستيمير_لاب_1": "snowballstemmer.portuguese_stemmer.lab1",
    "سنوبول_بورتوجويس_ستيمير_لاب_2": "snowballstemmer.portuguese_stemmer.lab2",
    "سنوبول_بورتوجويس_ستيمير_لاب_3": "snowballstemmer.portuguese_stemmer.lab3",
    "سنوبول_بورتير_ستيمير_بورتير_ستيمير": "snowballstemmer.porter_stemmer.PorterStemmer",
    "سنوبول_بورتير_ستيمير_لاب_0": "snowballstemmer.porter_stemmer.lab0",
    "سنوبول_بورتير_ستيمير_لاب_1": "snowballstemmer.porter_stemmer.lab1",
    "سنوبول_بورتير_ستيمير_لاب_2": "snowballstemmer.porter_stemmer.lab2",
    "سنوبول_بوليش_ستيمير_بوليش_ستيمير": "snowballstemmer.polish_stemmer.PolishStemmer",
    "سنوبول_بوليش_ستيمير_لاب_0": "snowballstemmer.polish_stemmer.lab0",
    "سنوبول_بوليش_ستيمير_لاب_1": "snowballstemmer.polish_stemmer.lab1",
    "سنوبول_بيرسيان_ستيمير_بيرسيان_ستيمير": "snowballstemmer.persian_stemmer.PersianStemmer",
    "سنوبول_بيرسيان_ستيمير_لاب_0": "snowballstemmer.persian_stemmer.lab0",
    "سنوبول_بيرسيان_ستيمير_لاب_1": "snowballstemmer.persian_stemmer.lab1",
    "سنوبول_بيرسيان_ستيمير_لاب_2": "snowballstemmer.persian_stemmer.lab2",
    "سنوبول_تاميل_ستيمير_تاميل_ستيمير": "snowballstemmer.tamil_stemmer.TamilStemmer",
    "سنوبول_تاميل_ستيمير_لاب_0": "snowballstemmer.tamil_stemmer.lab0",
    "سنوبول_تاميل_ستيمير_لاب_1": "snowballstemmer.tamil_stemmer.lab1",
    "سنوبول_تاميل_ستيمير_لاب_2": "snowballstemmer.tamil_stemmer.lab2",
    "سنوبول_تاميل_ستيمير_لاب_3": "snowballstemmer.tamil_stemmer.lab3",
    "سنوبول_توركيش_ستيمير_توركيش_ستيمير": "snowballstemmer.turkish_stemmer.TurkishStemmer",
    "سنوبول_توركيش_ستيمير_لاب_0": "snowballstemmer.turkish_stemmer.lab0",
    "سنوبول_توركيش_ستيمير_لاب_1": "snowballstemmer.turkish_stemmer.lab1",
    "سنوبول_توركيش_ستيمير_لاب_2": "snowballstemmer.turkish_stemmer.lab2",
    "سنوبول_توركيش_ستيمير_لاب_3": "snowballstemmer.turkish_stemmer.lab3",
    "سنوبول_توركيش_ستيمير_لاب_4": "snowballstemmer.turkish_stemmer.lab4",
    "سنوبول_جريك_ستيمير_جريك_ستيمير": "snowballstemmer.greek_stemmer.GreekStemmer",
    "سنوبول_جريك_ستيمير_لاب_0": "snowballstemmer.greek_stemmer.lab0",
    "سنوبول_جريك_ستيمير_لاب_1": "snowballstemmer.greek_stemmer.lab1",
    "سنوبول_جيرمان_ستيمير_جيرمان_ستيمير": "snowballstemmer.german_stemmer.GermanStemmer",
    "سنوبول_جيرمان_ستيمير_لاب_0": "snowballstemmer.german_stemmer.lab0",
    "سنوبول_جيرمان_ستيمير_لاب_1": "snowballstemmer.german_stemmer.lab1",
    "سنوبول_جيرمان_ستيمير_لاب_2": "snowballstemmer.german_stemmer.lab2",
    "سنوبول_جيرمان_ستيمير_لاب_3": "snowballstemmer.german_stemmer.lab3",
    "سنوبول_دانيش_ستيمير_دانيش_ستيمير": "snowballstemmer.danish_stemmer.DanishStemmer",
    "سنوبول_دانيش_ستيمير_لاب_0": "snowballstemmer.danish_stemmer.lab0",
    "سنوبول_دانيش_ستيمير_لاب_1": "snowballstemmer.danish_stemmer.lab1",
    "سنوبول_دانيش_ستيمير_لاب_2": "snowballstemmer.danish_stemmer.lab2",
    "سنوبول_دوتش_بورتير_ستيمير_دوتش_بورتير_ستيمير": "snowballstemmer.dutch_porter_stemmer.DutchPorterStemmer",
    "سنوبول_دوتش_بورتير_ستيمير_لاب_0": "snowballstemmer.dutch_porter_stemmer.lab0",
    "سنوبول_دوتش_بورتير_ستيمير_لاب_1": "snowballstemmer.dutch_porter_stemmer.lab1",
    "سنوبول_دوتش_بورتير_ستيمير_لاب_2": "snowballstemmer.dutch_porter_stemmer.lab2",
    "سنوبول_دوتش_بورتير_ستيمير_لاب_3": "snowballstemmer.dutch_porter_stemmer.lab3",
    "سنوبول_دوتش_بورتير_ستيمير_لاب_4": "snowballstemmer.dutch_porter_stemmer.lab4",
    "سنوبول_دوتش_ستيمير_دوتش_ستيمير": "snowballstemmer.dutch_stemmer.DutchStemmer",
    "سنوبول_دوتش_ستيمير_لاب_0": "snowballstemmer.dutch_stemmer.lab0",
    "سنوبول_دوتش_ستيمير_لاب_1": "snowballstemmer.dutch_stemmer.lab1",
    "سنوبول_دوتش_ستيمير_لاب_2": "snowballstemmer.dutch_stemmer.lab2",
    "سنوبول_روسيان_ستيمير_روسيان_ستيمير": "snowballstemmer.russian_stemmer.RussianStemmer",
    "سنوبول_روسيان_ستيمير_لاب_0": "snowballstemmer.russian_stemmer.lab0",
    "سنوبول_روسيان_ستيمير_لاب_1": "snowballstemmer.russian_stemmer.lab1",
    "سنوبول_روسيان_ستيمير_لاب_2": "snowballstemmer.russian_stemmer.lab2",
    "سنوبول_روسيان_ستيمير_لاب_3": "snowballstemmer.russian_stemmer.lab3",
    "سنوبول_رومانيان_ستيمير_رومانيان_ستيمير": "snowballstemmer.romanian_stemmer.RomanianStemmer",
    "سنوبول_رومانيان_ستيمير_لاب_0": "snowballstemmer.romanian_stemmer.lab0",
    "سنوبول_رومانيان_ستيمير_لاب_1": "snowballstemmer.romanian_stemmer.lab1",
    "سنوبول_رومانيان_ستيمير_لاب_2": "snowballstemmer.romanian_stemmer.lab2",
    "سنوبول_رومانيان_ستيمير_لاب_3": "snowballstemmer.romanian_stemmer.lab3",
    "سنوبول_سبانيش_ستيمير_سبانيش_ستيمير": "snowballstemmer.spanish_stemmer.SpanishStemmer",
    "سنوبول_سبانيش_ستيمير_لاب_0": "snowballstemmer.spanish_stemmer.lab0",
    "سنوبول_سبانيش_ستيمير_لاب_1": "snowballstemmer.spanish_stemmer.lab1",
    "سنوبول_سبانيش_ستيمير_لاب_2": "snowballstemmer.spanish_stemmer.lab2",
    "سنوبول_سبانيش_ستيمير_لاب_3": "snowballstemmer.spanish_stemmer.lab3",
    "سنوبول_ستيمير": "snowballstemmer.stemmer",
    "سنوبول_سويديش_ستيمير_سويديش_ستيمير": "snowballstemmer.swedish_stemmer.SwedishStemmer",
    "سنوبول_سويديش_ستيمير_لاب_0": "snowballstemmer.swedish_stemmer.lab0",
    "سنوبول_سويديش_ستيمير_لاب_1": "snowballstemmer.swedish_stemmer.lab1",
    "سنوبول_سيربيان_ستيمير_سيربيان_ستيمير": "snowballstemmer.serbian_stemmer.SerbianStemmer",
    "سنوبول_سيربيان_ستيمير_لاب_0": "snowballstemmer.serbian_stemmer.lab0",
    "سنوبول_سيربيان_ستيمير_لاب_1": "snowballstemmer.serbian_stemmer.lab1",
    "سنوبول_سيربيان_ستيمير_لاب_2": "snowballstemmer.serbian_stemmer.lab2",
    "سنوبول_سيربيان_ستيمير_لاب_3": "snowballstemmer.serbian_stemmer.lab3",
    "سنوبول_سيسوثو_ستيمير_سيسوثو_ستيمير": "snowballstemmer.sesotho_stemmer.SesothoStemmer",
    "سنوبول_سيسوثو_ستيمير_لاب_0": "snowballstemmer.sesotho_stemmer.lab0",
    "سنوبول_فرينتش_ستيمير_فرينتش_ستيمير": "snowballstemmer.french_stemmer.FrenchStemmer",
    "سنوبول_فرينتش_ستيمير_لاب_0": "snowballstemmer.french_stemmer.lab0",
    "سنوبول_فرينتش_ستيمير_لاب_1": "snowballstemmer.french_stemmer.lab1",
    "سنوبول_فرينتش_ستيمير_لاب_2": "snowballstemmer.french_stemmer.lab2",
    "سنوبول_فرينتش_ستيمير_لاب_3": "snowballstemmer.french_stemmer.lab3",
    "سنوبول_فرينتش_ستيمير_لاب_4": "snowballstemmer.french_stemmer.lab4",
    "سنوبول_فينيش_ستيمير_فينيش_ستيمير": "snowballstemmer.finnish_stemmer.FinnishStemmer",
    "سنوبول_فينيش_ستيمير_لاب_0": "snowballstemmer.finnish_stemmer.lab0",
    "سنوبول_فينيش_ستيمير_لاب_1": "snowballstemmer.finnish_stemmer.lab1",
    "سنوبول_فينيش_ستيمير_لاب_2": "snowballstemmer.finnish_stemmer.lab2",
    "سنوبول_كاتالان_ستيمير_كاتالان_ستيمير": "snowballstemmer.catalan_stemmer.CatalanStemmer",
    "سنوبول_كاتالان_ستيمير_لاب_0": "snowballstemmer.catalan_stemmer.lab0",
    "سنوبول_كاتالان_ستيمير_لاب_1": "snowballstemmer.catalan_stemmer.lab1",
    "سنوبول_كزيتش_ستيمير_كزيتش_ستيمير": "snowballstemmer.czech_stemmer.CzechStemmer",
    "سنوبول_كزيتش_ستيمير_لاب_0": "snowballstemmer.czech_stemmer.lab0",
    "سنوبول_كزيتش_ستيمير_لاب_1": "snowballstemmer.czech_stemmer.lab1",
    "سنوبول_ليثوانيان_ستيمير_لاب_0": "snowballstemmer.lithuanian_stemmer.lab0",
    "سنوبول_ليثوانيان_ستيمير_لاب_1": "snowballstemmer.lithuanian_stemmer.lab1",
    "سنوبول_ليثوانيان_ستيمير_ليثوانيان_ستيمير": "snowballstemmer.lithuanian_stemmer.LithuanianStemmer",
    "سنوبول_نورويجيان_ستيمير_لاب_0": "snowballstemmer.norwegian_stemmer.lab0",
    "سنوبول_نورويجيان_ستيمير_لاب_1": "snowballstemmer.norwegian_stemmer.lab1",
    "سنوبول_نورويجيان_ستيمير_لاب_2": "snowballstemmer.norwegian_stemmer.lab2",
    "سنوبول_نورويجيان_ستيمير_نورويجيان_ستيمير": "snowballstemmer.norwegian_stemmer.NorwegianStemmer",
    "سنوبول_نيبالي_ستيمير_لاب_0": "snowballstemmer.nepali_stemmer.lab0",
    "سنوبول_نيبالي_ستيمير_لاب_1": "snowballstemmer.nepali_stemmer.lab1",
    "سنوبول_نيبالي_ستيمير_لاب_2": "snowballstemmer.nepali_stemmer.lab2",
    "سنوبول_نيبالي_ستيمير_نيبالي_ستيمير": "snowballstemmer.nepali_stemmer.NepaliStemmer",
    "سنوبول_هونجاريان_ستيمير_لاب_0": "snowballstemmer.hungarian_stemmer.lab0",
    "سنوبول_هونجاريان_ستيمير_لاب_1": "snowballstemmer.hungarian_stemmer.lab1",
    "سنوبول_هونجاريان_ستيمير_لاب_2": "snowballstemmer.hungarian_stemmer.lab2",
    "سنوبول_هونجاريان_ستيمير_هونجاريان_ستيمير": "snowballstemmer.hungarian_stemmer.HungarianStemmer",
    "سنوبول_هيندي_ستيمير_هيندي_ستيمير": "snowballstemmer.hindi_stemmer.HindiStemmer",
    "سنوبول_وكرينيان_ستيمير_لاب_0": "snowballstemmer.ukrainian_stemmer.lab0",
    "سنوبول_وكرينيان_ستيمير_لاب_1": "snowballstemmer.ukrainian_stemmer.lab1",
    "سنوبول_وكرينيان_ستيمير_لاب_2": "snowballstemmer.ukrainian_stemmer.lab2",
    "سنوبول_وكرينيان_ستيمير_لاب_3": "snowballstemmer.ukrainian_stemmer.lab3",
    "سنوبول_وكرينيان_ستيمير_وكرينيان_ستيمير": "snowballstemmer.ukrainian_stemmer.UkrainianStemmer",
    "سنوبول_يتاليان_ستيمير_لاب_0": "snowballstemmer.italian_stemmer.lab0",
    "سنوبول_يتاليان_ستيمير_لاب_1": "snowballstemmer.italian_stemmer.lab1",
    "سنوبول_يتاليان_ستيمير_لاب_2": "snowballstemmer.italian_stemmer.lab2",
    "سنوبول_يتاليان_ستيمير_لاب_3": "snowballstemmer.italian_stemmer.lab3",
    "سنوبول_يتاليان_ستيمير_يتاليان_ستيمير": "snowballstemmer.italian_stemmer.ItalianStemmer",
    "سنوبول_يديش_ستيمير_لاب_0": "snowballstemmer.yiddish_stemmer.lab0",
    "سنوبول_يديش_ستيمير_لاب_1": "snowballstemmer.yiddish_stemmer.lab1",
    "سنوبول_يديش_ستيمير_لاب_2": "snowballstemmer.yiddish_stemmer.lab2",
    "سنوبول_يديش_ستيمير_لاب_3": "snowballstemmer.yiddish_stemmer.lab3",
    "سنوبول_يديش_ستيمير_لاب_4": "snowballstemmer.yiddish_stemmer.lab4",
    "سنوبول_يديش_ستيمير_يديش_ستيمير": "snowballstemmer.yiddish_stemmer.YiddishStemmer",
    "سنوبول_يرليموديرنينجليش_ستيمير_لاب_0": "snowballstemmer.earlymodernenglish_stemmer.lab0",
    "سنوبول_يرليموديرنينجليش_ستيمير_لاب_1": "snowballstemmer.earlymodernenglish_stemmer.lab1",
    "سنوبول_يرليموديرنينجليش_ستيمير_لاب_2": "snowballstemmer.earlymodernenglish_stemmer.lab2",
    "سنوبول_يرليموديرنينجليش_ستيمير_لاب_3": "snowballstemmer.earlymodernenglish_stemmer.lab3",
    "سنوبول_يرليموديرنينجليش_ستيمير_يرليموديرنينجليش_ستيمير": "snowballstemmer.earlymodernenglish_stemmer.EarlymodernenglishStemmer",
    "سنوبول_يريش_ستيمير_لاب_0": "snowballstemmer.irish_stemmer.lab0",
    "سنوبول_يريش_ستيمير_لاب_1": "snowballstemmer.irish_stemmer.lab1",
    "سنوبول_يريش_ستيمير_يريش_ستيمير": "snowballstemmer.irish_stemmer.IrishStemmer",
    "سنوبول_يسبيرانتو_ستيمير_لاب_0": "snowballstemmer.esperanto_stemmer.lab0",
    "سنوبول_يسبيرانتو_ستيمير_لاب_1": "snowballstemmer.esperanto_stemmer.lab1",
    "سنوبول_يسبيرانتو_ستيمير_لاب_2": "snowballstemmer.esperanto_stemmer.lab2",
    "سنوبول_يسبيرانتو_ستيمير_يسبيرانتو_ستيمير": "snowballstemmer.esperanto_stemmer.EsperantoStemmer",
    "سنوبول_يستونيان_ستيمير_لاب_0": "snowballstemmer.estonian_stemmer.lab0",
    "سنوبول_يستونيان_ستيمير_لاب_1": "snowballstemmer.estonian_stemmer.lab1",
    "سنوبول_يستونيان_ستيمير_لاب_2": "snowballstemmer.estonian_stemmer.lab2",
    "سنوبول_يستونيان_ستيمير_يستونيان_ستيمير": "snowballstemmer.estonian_stemmer.EstonianStemmer",
    "سنوبول_ينجليش_ستيمير_لاب_0": "snowballstemmer.english_stemmer.lab0",
    "سنوبول_ينجليش_ستيمير_لاب_1": "snowballstemmer.english_stemmer.lab1",
    "سنوبول_ينجليش_ستيمير_لاب_2": "snowballstemmer.english_stemmer.lab2",
    "سنوبول_ينجليش_ستيمير_لاب_3": "snowballstemmer.english_stemmer.lab3",
    "سنوبول_ينجليش_ستيمير_ينجليش_ستيمير": "snowballstemmer.english_stemmer.EnglishStemmer",
    "سنوبول_يندونيسيان_ستيمير_لاب_0": "snowballstemmer.indonesian_stemmer.lab0",
    "سنوبول_يندونيسيان_ستيمير_لاب_1": "snowballstemmer.indonesian_stemmer.lab1",
    "سنوبول_يندونيسيان_ستيمير_يندونيسيان_ستيمير": "snowballstemmer.indonesian_stemmer.IndonesianStemmer",
}

SNOWBALLSTEMMER_CONSTS = {
}

IMPORT_MODULES = ['snowballstemmer', 'snowballstemmer.among', 'snowballstemmer.arabic_stemmer', 'snowballstemmer.armenian_stemmer', 'snowballstemmer.basestemmer', 'snowballstemmer.basque_stemmer', 'snowballstemmer.catalan_stemmer', 'snowballstemmer.czech_stemmer', 'snowballstemmer.danish_stemmer', 'snowballstemmer.dutch_porter_stemmer', 'snowballstemmer.dutch_stemmer', 'snowballstemmer.earlymodernenglish_stemmer', 'snowballstemmer.english_stemmer', 'snowballstemmer.esperanto_stemmer', 'snowballstemmer.estonian_stemmer', 'snowballstemmer.finnish_stemmer', 'snowballstemmer.french_stemmer', 'snowballstemmer.german_stemmer', 'snowballstemmer.greek_stemmer', 'snowballstemmer.hindi_stemmer', 'snowballstemmer.hungarian_stemmer', 'snowballstemmer.indonesian_stemmer', 'snowballstemmer.irish_stemmer', 'snowballstemmer.italian_stemmer', 'snowballstemmer.lithuanian_stemmer', 'snowballstemmer.nepali_stemmer', 'snowballstemmer.norwegian_stemmer', 'snowballstemmer.persian_stemmer', 'snowballstemmer.polish_stemmer', 'snowballstemmer.porter_stemmer', 'snowballstemmer.portuguese_stemmer', 'snowballstemmer.romanian_stemmer', 'snowballstemmer.russian_stemmer', 'snowballstemmer.serbian_stemmer', 'snowballstemmer.sesotho_stemmer', 'snowballstemmer.spanish_stemmer', 'snowballstemmer.swedish_stemmer', 'snowballstemmer.tamil_stemmer', 'snowballstemmer.turkish_stemmer', 'snowballstemmer.ukrainian_stemmer', 'snowballstemmer.yiddish_stemmer']
IMPORT_CHECK = r"(?<![\w.])(?:snowballstemmer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNOWBALLSTEMMER_HELP = [
    "# snowballstemmer - جذّاع Snowball",
]

_SNOWBALLSTEMMER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snowballstemmer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNOWBALLSTEMMER_CONSTS:
        return SNOWBALLSTEMMER_CONSTS[word]
    if word in SNOWBALLSTEMMER_FUNCS:
        return SNOWBALLSTEMMER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNOWBALLSTEMMER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNOWBALLSTEMMER_TOKEN.sub(_snowballstemmer_replace, text)
