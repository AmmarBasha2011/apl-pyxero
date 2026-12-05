"""مولّد تلقائياً — مكتبة pyxero لـ APL.

مكتبة xero للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xero، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYXERO_FUNCS = {
    "كسيرو_ابي_بروجيكت": "xero.api.Project",
    "كسيرو_ابي_بيرول": "xero.api.Payroll",
    "كسيرو_ابي_فيليس": "xero.api.Files",
    "كسيرو_ابي_كسيرو": "xero.api.Xero",
    "كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس": "xero.auth.OAuth2PKCECredentials",
    "كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس_انتظار_فور_رد_نداء": "xero.auth.OAuth2PKCECredentials.wait_for_callback",
    "كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس_جلب_توكين": "xero.auth.OAuth2PKCECredentials.get_token",
    "كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس_فيريفي_ورل": "xero.auth.OAuth2PKCECredentials.verify_url",
    "كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس_لوجون": "xero.auth.OAuth2PKCECredentials.logon",
    "كسيرو_اوث_O_اوث_2_PKCE_كريدينتيالس_هاندل_خطأ": "xero.auth.OAuth2PKCECredentials.handle_error",
    "كسيرو_اوث_O_اوث_2_كريدينتيالس": "xero.auth.OAuth2Credentials",
    "كسيرو_اوث_O_اوث_2_كريدينتيالس_جلب_تينانتس": "xero.auth.OAuth2Credentials.get_tenants",
    "كسيرو_اوث_O_اوث_2_كريدينتيالس_جينيرات_ورل": "xero.auth.OAuth2Credentials.generate_url",
    "كسيرو_اوث_O_اوث_2_كريدينتيالس_ريفريش": "xero.auth.OAuth2Credentials.refresh",
    "كسيرو_اوث_O_اوث_2_كريدينتيالس_ضبط_افتراضي_تينانت": "xero.auth.OAuth2Credentials.set_default_tenant",
    "كسيرو_اوث_O_اوث_2_كريدينتيالس_فيريفي": "xero.auth.OAuth2Credentials.verify",
    "كسيرو_اوث_O_اوث_2_كريدينتيالس_منتهي": "xero.auth.OAuth2Credentials.expired",
    "كسيرو_اوث_PKCE_اوث_ريسيفير": "xero.auth.PKCEAuthReceiver",
    "كسيرو_اوث_PKCE_اوث_ريسيفير_أغلق_سيرفير": "xero.auth.PKCEAuthReceiver.close_server",
    "كسيرو_اوث_PKCE_اوث_ريسيفير_دو_GET": "xero.auth.PKCEAuthReceiver.do_GET",
    "كسيرو_اوث_PKCE_اوث_ريسيفير_سيند_اكسيس_وك": "xero.auth.PKCEAuthReceiver.send_access_ok",
    "كسيرو_اوث_PKCE_اوث_ريسيفير_سيند_خطأ_باج": "xero.auth.PKCEAuthReceiver.send_error_page",
    "كسيرو_اوث_PKCE_اوث_ريسيفير_شوتدون": "xero.auth.PKCEAuthReceiver.shutdown",
    "كسيرو_اوث_بارتنير_كريدينتيالس": "xero.auth.PartnerCredentials",
    "كسيرو_اوث_بارتنير_كريدينتيالس_ريفريش": "xero.auth.PartnerCredentials.refresh",
    "كسيرو_اوث_بريفات_كريدينتيالس": "xero.auth.PrivateCredentials",
    "كسيرو_اوث_بوبليك_كريدينتيالس": "xero.auth.PublicCredentials",
    "كسيرو_اوث_بوبليك_كريدينتيالس_فيريفي": "xero.auth.PublicCredentials.verify",
    "كسيرو_اوث_بوبليك_كريدينتيالس_منتهي": "xero.auth.PublicCredentials.expired",
    "كسيرو_باسيماناجير_أساس_ماناجير": "xero.basemanager.BaseManager",
    "كسيرو_باسيماناجير_أساس_ماناجير_بريبار_فيلتيرينج_تاريخ": "xero.basemanager.BaseManager.prepare_filtering_date",
    "كسيرو_باسيماناجير_أساس_ماناجير_بوت_اتاتشمينت": "xero.basemanager.BaseManager.put_attachment",
    "كسيرو_باسيماناجير_أساس_ماناجير_جلب_اتاتشمينت": "xero.basemanager.BaseManager.get_attachment",
    "كسيرو_باسيماناجير_أساس_ماناجير_ساف_ور_بوت": "xero.basemanager.BaseManager.save_or_put",
    "كسيرو_باسيماناجير_أساس_ماناجير_قاموس_إلى_كسمل": "xero.basemanager.BaseManager.dict_to_xml",
    "كسيرو_بروجيكتماناجير_بروجيكت_ماناجير": "xero.projectmanager.ProjectManager",
    "كسيرو_بروجيكتماناجير_بروجيكت_ماناجير_إنشاء_ور_ساف": "xero.projectmanager.ProjectManager.create_or_save",
    "كسيرو_بروجيكتماناجير_بروجيكت_ماناجير_فيلينام": "xero.projectmanager.ProjectManager.filename",
    "كسيرو_بيرولماناجير_بيرول_ماناجير": "xero.payrollmanager.PayrollManager",
    "كسيرو_بيمينتماناجير_بيمينت_ماناجير": "xero.paymentmanager.PaymentManager",
    "كسيرو_فيليسماناجير_فيليس_ماناجير": "xero.filesmanager.FilesManager",
    "كسيرو_فيليسماناجير_فيليس_ماناجير_إنشاء_ور_ساف": "xero.filesmanager.FilesManager.create_or_save",
    "كسيرو_كونستانتس_كسيرو_سكوبيس": "xero.constants.XeroScopes",
    "كسيرو_ماناجير_ماناجير": "xero.manager.Manager",
    "كسيرو_وتيلس_بارس_تاريخ": "xero.utils.parse_date",
    "كسيرو_وتيلس_جسون_حمّل_وبجيكت_هوك": "xero.utils.json_load_object_hook",
    "كسيرو_وتيلس_ريسولف_وسير_اجينت": "xero.utils.resolve_user_agent",
    "كسيرو_وتيلس_سينجولار": "xero.utils.singular",
    "كسيرو_وتيلس_يسبلورال": "xero.utils.isplural",
    "كسيرو_يكسيبتيونس_كسيرو_استثناء": "xero.exceptions.XeroException",
    "كسيرو_يكسيبتيونس_كسيرو_استثناء_ونكنون": "xero.exceptions.XeroExceptionUnknown",
    "كسيرو_يكسيبتيونس_كسيرو_اكسيس_دينيد": "xero.exceptions.XeroAccessDenied",
    "كسيرو_يكسيبتيونس_كسيرو_باد_ريكويست": "xero.exceptions.XeroBadRequest",
    "كسيرو_يكسيبتيونس_كسيرو_تينانت_يد_نوت_ضبط": "xero.exceptions.XeroTenantIdNotSet",
    "كسيرو_يكسيبتيونس_كسيرو_فوربيدين": "xero.exceptions.XeroForbidden",
    "كسيرو_يكسيبتيونس_كسيرو_معدل_حد_يكسيديد": "xero.exceptions.XeroRateLimitExceeded",
    "كسيرو_يكسيبتيونس_كسيرو_نوت_افيلابل": "xero.exceptions.XeroNotAvailable",
    "كسيرو_يكسيبتيونس_كسيرو_نوت_فاوند": "xero.exceptions.XeroNotFound",
    "كسيرو_يكسيبتيونس_كسيرو_نوت_فيريفيد": "xero.exceptions.XeroNotVerified",
    "كسيرو_يكسيبتيونس_كسيرو_نوت_يمبليمينتيد": "xero.exceptions.XeroNotImplemented",
    "كسيرو_يكسيبتيونس_كسيرو_وناوثوريزيد": "xero.exceptions.XeroUnauthorized",
    "كسيرو_يكسيبتيونس_كسيرو_ونسوبورتيد_ميديا_نوع": "xero.exceptions.XeroUnsupportedMediaType",
    "كسيرو_يكسيبتيونس_كسيرو_ينتيرنال_خطأ": "xero.exceptions.XeroInternalError",
}

PYXERO_CONSTS = {
    "كسيرو_اوث_OAUTH_يكسبيري_ثوانٍ": "xero.auth.OAUTH_EXPIRY_SECONDS",
    "كسيرو_اوث_XERO_BASE_URL": "xero.auth.XERO_BASE_URL",
    "كسيرو_اوث_XERO_وث2_TOKEN_URL": "xero.auth.XERO_OAUTH2_TOKEN_URL",
    "كسيرو_اوث_XERO_وث2_اوثوريز_URL": "xero.auth.XERO_OAUTH2_AUTHORIZE_URL",
    "كسيرو_اوث_XERO_وث2_كونيكتيونس_URL": "xero.auth.XERO_OAUTH2_CONNECTIONS_URL",
    "كسيرو_اوث_اكسيس_TOKEN_URL": "xero.auth.ACCESS_TOKEN_URL",
    "كسيرو_اوث_اوثوريز_URL": "xero.auth.AUTHORIZE_URL",
    "كسيرو_اوث_ريكويست_TOKEN_URL": "xero.auth.REQUEST_TOKEN_URL",
    "كسيرو_اوث_سيجناتور_HMAC": "xero.auth.SIGNATURE_HMAC",
    "كسيرو_اوث_سيجناتور_RSA": "xero.auth.SIGNATURE_RSA",
    "كسيرو_اوث_سيجناتور_TYPE_AUTH_هيدير": "xero.auth.SIGNATURE_TYPE_AUTH_HEADER",
    "كسيرو_بروجيكتماناجير_XERO_بروجيكتس_URL": "xero.projectmanager.XERO_PROJECTS_URL",
    "كسيرو_بيرولماناجير_XERO_بيرول_URL": "xero.payrollmanager.XERO_PAYROLL_URL",
    "كسيرو_بيمينتماناجير_XERO_API_URL": "xero.paymentmanager.XERO_API_URL",
    "كسيرو_فيليسماناجير_XERO_FILES_URL": "xero.filesmanager.XERO_FILES_URL",
    "كسيرو_كونستانتس_XERO_API_URL": "xero.constants.XERO_API_URL",
    "كسيرو_كونستانتس_XERO_BASE_URL": "xero.constants.XERO_BASE_URL",
    "كسيرو_كونستانتس_XERO_FILES_URL": "xero.constants.XERO_FILES_URL",
    "كسيرو_كونستانتس_XERO_بروجيكتس_URL": "xero.constants.XERO_PROJECTS_URL",
    "كسيرو_كونستانتس_XERO_بيرول_URL": "xero.constants.XERO_PAYROLL_URL",
    "كسيرو_كونستانتس_XERO_وث2_TOKEN_URL": "xero.constants.XERO_OAUTH2_TOKEN_URL",
    "كسيرو_كونستانتس_XERO_وث2_اوثوريز_URL": "xero.constants.XERO_OAUTH2_AUTHORIZE_URL",
    "كسيرو_كونستانتس_XERO_وث2_كونيكتيونس_URL": "xero.constants.XERO_OAUTH2_CONNECTIONS_URL",
    "كسيرو_كونستانتس_اكسيس_TOKEN_URL": "xero.constants.ACCESS_TOKEN_URL",
    "كسيرو_كونستانتس_اوثوريز_URL": "xero.constants.AUTHORIZE_URL",
    "كسيرو_كونستانتس_ريكويست_TOKEN_URL": "xero.constants.REQUEST_TOKEN_URL",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_EMAIL": "xero.constants.XeroScopes.EMAIL",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_FILES": "xero.constants.XeroScopes.FILES",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_FILES_READ": "xero.constants.XeroScopes.FILES_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اسيتس": "xero.constants.XeroScopes.ASSETS",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اسيتس_READ": "xero.constants.XeroScopes.ASSETS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_اتاتشمينتس": "xero.constants.XeroScopes.ACCOUNTING_ATTACHMENTS",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_اتاتشمينتس_READ": "xero.constants.XeroScopes.ACCOUNTING_ATTACHMENTS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_ترانساكتيونس": "xero.constants.XeroScopes.ACCOUNTING_TRANSACTIONS",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_ترانساكتيونس_READ": "xero.constants.XeroScopes.ACCOUNTING_TRANSACTIONS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_جاورنالس_READ": "xero.constants.XeroScopes.ACCOUNTING_JOURNALS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_ريبورتس_READ": "xero.constants.XeroScopes.ACCOUNTING_REPORTS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_سيتينجس": "xero.constants.XeroScopes.ACCOUNTING_SETTINGS",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_سيتينجس_READ": "xero.constants.XeroScopes.ACCOUNTING_SETTINGS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_كونتاكتس": "xero.constants.XeroScopes.ACCOUNTING_CONTACTS",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_اكاونتينج_كونتاكتس_READ": "xero.constants.XeroScopes.ACCOUNTING_CONTACTS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بانكفيدس": "xero.constants.XeroScopes.BANKFEEDS",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بروجيكتس": "xero.constants.XeroScopes.PROJECTS",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بروجيكتس_READ": "xero.constants.XeroScopes.PROJECTS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بروفيل": "xero.constants.XeroScopes.PROFILE",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_بيرونس": "xero.constants.XeroScopes.PAYROLL_PAYRUNS",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_بيرونس_READ": "xero.constants.XeroScopes.PAYROLL_PAYRUNS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_بيسليب": "xero.constants.XeroScopes.PAYROLL_PAYSLIP",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_بيسليب_READ": "xero.constants.XeroScopes.PAYROLL_PAYSLIP_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_تيميشيتس": "xero.constants.XeroScopes.PAYROLL_TIMESHEETS",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_تيميشيتس_READ": "xero.constants.XeroScopes.PAYROLL_TIMESHEETS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_سيتينجس": "xero.constants.XeroScopes.PAYROLL_SETTINGS",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_سيتينجس_READ": "xero.constants.XeroScopes.PAYROLL_SETTINGS_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_يمبلويس": "xero.constants.XeroScopes.PAYROLL_EMPLOYEES",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيرول_يمبلويس_READ": "xero.constants.XeroScopes.PAYROLL_EMPLOYEES_READ",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_بيمينتسيرفيسيس": "xero.constants.XeroScopes.PAYMENTSERVICES",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_وبينيد": "xero.constants.XeroScopes.OPENID",
    "كسيرو_كونستانتس_كسيرو_سكوبيس_وفلين_اكسيس": "xero.constants.XeroScopes.OFFLINE_ACCESS",
    "كسيرو_ماناجير_XERO_API_URL": "xero.manager.XERO_API_URL",
}

IMPORT_MODULES = ['xero', 'xero.api', 'xero.auth', 'xero.basemanager', 'xero.constants', 'xero.exceptions', 'xero.filesmanager', 'xero.manager', 'xero.paymentmanager', 'xero.payrollmanager', 'xero.projectmanager', 'xero.utils']
IMPORT_CHECK = r"(?<![\w.])(?:xero)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYXERO_HELP = [
    "# pyxero - مكتبة xero للغة APL",
]

_PYXERO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyxero_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYXERO_CONSTS:
        return PYXERO_CONSTS[word]
    if word in PYXERO_FUNCS:
        return PYXERO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYXERO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYXERO_TOKEN.sub(_pyxero_replace, text)
