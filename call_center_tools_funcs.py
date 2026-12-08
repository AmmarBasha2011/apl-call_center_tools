"""مولّد تلقائياً — مكتبة call_center_tools لـ APL.

مكتبة call_center_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية call_center_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CALL_CENTER_TOOLS_FUNCS = {
    "استدعاء_سينتير_تولس_ستافينج_أضف_شرينكاج": "call_center_tools.staffing.add_shrinkage",
    "استدعاء_سينتير_تولس_ستافينج_اجينتس_إلى_ميت_وكوبانسي": "call_center_tools.staffing.agents_to_meet_occupancy",
    "استدعاء_سينتير_تولس_ستافينج_ستافينج_بيانات": "call_center_tools.staffing.StaffingData",
    "استدعاء_سينتير_تولس_ستافينج_كالك_ترافيك_ينتينسيتي": "call_center_tools.staffing.calc_traffic_intensity",
    "استدعاء_سينتير_تولس_ستافينج_كالك_ستافينج": "call_center_tools.staffing.calc_staffing",
    "استدعاء_سينتير_تولس_ستافينج_كالك_سيرفيك_ليفيل": "call_center_tools.staffing.calc_service_level",
    "استدعاء_سينتير_تولس_ستافينج_كالك_كالس_بير_ساعة": "call_center_tools.staffing.calc_calls_per_hour",
    "استدعاء_سينتير_تولس_ستافينج_كالك_متوسط_سبيد_من_انسوير": "call_center_tools.staffing.calc_average_speed_of_answer",
    "استدعاء_سينتير_تولس_ستافينج_كالك_وكوبانسي": "call_center_tools.staffing.calc_occupancy",
    "استدعاء_سينتير_تولس_ستافينج_كالك_يميديات_انسوير": "call_center_tools.staffing.calc_immediate_answer",
    "استدعاء_سينتير_تولس_ستافينج_وقت_ونيت": "call_center_tools.staffing.TimeUnit",
    "استدعاء_سينتير_تولس_يرلانج_يرلانج_ب": "call_center_tools.erlang.erlang_b",
    "استدعاء_سينتير_تولس_يرلانج_يرلانج_ك": "call_center_tools.erlang.erlang_c",
}

CALL_CENTER_TOOLS_CONSTS = {
}

IMPORT_MODULES = ['call_center_tools', 'call_center_tools.erlang', 'call_center_tools.staffing']
IMPORT_CHECK = r"(?<![\w.])(?:call_center_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CALL_CENTER_TOOLS_HELP = [
    "# call_center_tools - مكتبة call_center_tools للغة APL",
]

_CALL_CENTER_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _call_center_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CALL_CENTER_TOOLS_CONSTS:
        return CALL_CENTER_TOOLS_CONSTS[word]
    if word in CALL_CENTER_TOOLS_FUNCS:
        return CALL_CENTER_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CALL_CENTER_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CALL_CENTER_TOOLS_TOKEN.sub(_call_center_tools_replace, text)
