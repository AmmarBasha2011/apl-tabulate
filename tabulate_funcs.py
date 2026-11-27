"""مكتبة tabulate للغة APL — كلمات عربية كاملة حول حزمة Python: tabulate.

جداول نصية مرتبة من القوائم والصفوف، بأنماط جاهزة.

كل كلمة عربية هنا بتتقابل مع مسار Python كامل، والمكتبة مابتلمسش نواة اللغة.
"""

import re

TABULATE_FUNCS = {
    "جدول_نصي": "tabulate.tabulate",
    "فاصل_أعمدة_جدول": "tabulate.simple_separated_format",
}

TABULATE_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(map(re.escape, TABULATE_FUNCS.keys()), key=len, reverse=True)) + r")\s*\("

TABULATE_CONSTANTS = {
    "سطر_فاصل_جدول": "tabulate.SEPARATING_LINE",
    "حفظ_المسافات": "tabulate.PRESERVE_WHITESPACE",
    "نمط_شبكة": "'grid'",
    "نمط_بسيط": "'simple'",
    "نمط_عادي": "'plain'",
    "نمط_ماركداون": "'github'",
    "نمط_أنيق": "'fancy_grid'",
    "نمط_أنابيب": "'pipe'",
    "نمط_csv": "'csv'",
    "نمط_psql": "'psql'",
    "نمط_مستدير": "'rounded_grid'",
    "نمط_خفيف": "'simple_grid'",
    "نمط_ثقيل": "'heavy_grid'",
    "نمط_مزدوج": "'double_grid'",
    "نمط_كتابي": "'latex_booktabs'",
    "نمط_وسائط": "'mediawiki'",
    "نمط_html": "'html'",
    "نمط_rst": "'rst'",
    "نمط_منظم": "'orgtbl'",
    "نمط_tsv": "'tsv'",
    "نمط_يوتيوب": "'youtrack'",
    "نمط_جيرا": "'jira'",
    "نمط_طويل": "'latex_longtable'",
}

TABULATE_CONSTANT_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(map(re.escape, TABULATE_CONSTANTS.keys()), key=len, reverse=True)) + r")(?![\w\u0600-\u06FF])"

IMPORT_MODULES = ['tabulate']
IMPORT_CHECK = r"(?<![\w.])(?:tabulate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TABULATE_HELP = [
    "جدول_نصي([[1, 2], [3, 4]], headers=[\"أ\", \"ب\"]) — جدول نصي",
    "جدول_نصي(بيانات, tablefmt=نمط_شبكة) — شكل الجدول",
]
