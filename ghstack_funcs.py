"""مولّد تلقائياً — مكتبة ghstack لـ APL.

مكتبة ghstack للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ghstack، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GHSTACK_FUNCS = {
    "غستاك_إعداد_إعداد": "ghstack.config.Config",
    "غستاك_إعداد_اقرأ_إعداد": "ghstack.config.read_config",
    "غستاك_إعداد_جد_إعداد_مسار": "ghstack.config.find_config_path",
    "غستاك_إعداد_جلب_غ_كلي_كريدينتيالس": "ghstack.config.get_gh_cli_credentials",
    "غستاك_إعداد_جلب_مسار_فروم_ينف_فار": "ghstack.config.get_path_from_env_var",
    "غستاك_إعداد_حدّث_إعداد_خيار": "ghstack.config.update_config_option",
    "غستاك_إعداد_هل_غ_كلي_افيلابل": "ghstack.config.is_gh_cli_available",
    "غستاك_اسينك_سكريبت_شغّل_مسار": "ghstack.async_script.run_path",
    "غستاك_اسينك_سكريبت_مين": "ghstack.async_script.main",
    "غستاك_اكتيون_مين": "ghstack.action.main",
    "غستاك_بول_مين": "ghstack.pull.main",
    "غستاك_تريليرس_بارس_ميساج": "ghstack.trailers.parse_message",
    "غستاك_تريليرس_جد_تريلير_بلوك_بدء": "ghstack.trailers.find_trailer_block_start",
    "غستاك_تريليرس_هل_تريلير_بلوك": "ghstack.trailers.is_trailer_block",
    "غستاك_تريليرس_ينتيربريت_تريليرس": "ghstack.trailers.interpret_trailers",
    "غستاك_تزامن_مين": "ghstack.sync.main",
    "غستاك_تشيري_بيك_مين": "ghstack.cherry_pick.main",
    "غستاك_تشيكاوت_مين": "ghstack.checkout.main",
    "غستاك_جبج_سيجن_جبج_ارجس_يف_نيسيساري": "ghstack.gpg_sign.gpg_args_if_necessary",
    "غستاك_جيت_بارس_هيدير": "ghstack.git.parse_header",
    "غستاك_جيت_قسّم_هيدير": "ghstack.git.split_header",
    "غستاك_جيت_كوميت_هيدير": "ghstack.git.CommitHeader",
    "غستاك_جيت_كوميت_هيدير_اوثور": "ghstack.git.CommitHeader.author",
    "غستاك_جيت_كوميت_هيدير_اوثور_اسم": "ghstack.git.CommitHeader.author_name",
    "غستاك_جيت_كوميت_هيدير_اوثور_يميل": "ghstack.git.CommitHeader.author_email",
    "غستاك_جيت_كوميت_هيدير_بارينتس": "ghstack.git.CommitHeader.parents",
    "غستاك_جيت_كوميت_هيدير_باونداري": "ghstack.git.CommitHeader.boundary",
    "غستاك_جيت_كوميت_هيدير_تري": "ghstack.git.CommitHeader.tree",
    "غستاك_جيت_كوميت_هيدير_تيتل": "ghstack.git.CommitHeader.title",
    "غستاك_جيت_كوميت_هيدير_كوميت_مسج": "ghstack.git.CommitHeader.commit_msg",
    "غستاك_جيت_كوميت_هيدير_كوميت_يد": "ghstack.git.CommitHeader.commit_id",
    "غستاك_جيت_كونفيرت_هيدير": "ghstack.git.convert_header",
    "غستاك_جيثوب_جيت_هوب_يندبوينت": "ghstack.github.GitHubEndpoint",
    "غستاك_جيثوب_جيت_هوب_يندبوينت_اباتش": "ghstack.github.GitHubEndpoint.apatch",
    "غستاك_جيثوب_جيت_هوب_يندبوينت_ابوست": "ghstack.github.GitHubEndpoint.apost",
    "غستاك_جيثوب_جيت_هوب_يندبوينت_اجيت": "ghstack.github.GitHubEndpoint.aget",
    "غستاك_جيثوب_جيت_هوب_يندبوينت_اريست": "ghstack.github.GitHubEndpoint.arest",
    "غستاك_جيثوب_جيت_هوب_يندبوينت_بوش_هوك": "ghstack.github.GitHubEndpoint.push_hook",
    "غستاك_جيثوب_جيت_هوب_يندبوينت_جرافقل": "ghstack.github.GitHubEndpoint.graphql",
    "غستاك_جيثوب_جيت_هوب_يندبوينت_جلب_رأس_ريف": "ghstack.github.GitHubEndpoint.get_head_ref",
    "غستاك_جيثوب_جيت_هوب_يندبوينت_نوتيفي_ميرجيد": "ghstack.github.GitHubEndpoint.notify_merged",
    "غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت": "ghstack.github_real.RealGitHubEndpoint",
    "غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت_اريست": "ghstack.github_real.RealGitHubEndpoint.arest",
    "غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت_اكلوس": "ghstack.github_real.RealGitHubEndpoint.aclose",
    "غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت_بوش_هوك": "ghstack.github_real.RealGitHubEndpoint.push_hook",
    "غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت_جرافقل": "ghstack.github_real.RealGitHubEndpoint.graphql",
    "غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت_جلب_رأس_ريف": "ghstack.github_real.RealGitHubEndpoint.get_head_ref",
    "غستاك_جيثوب_نوت_فاوند_خطأ": "ghstack.github.NotFoundError",
    "غستاك_جيثوب_وتيلس_بارس_بول_ريكويست": "ghstack.github_utils.parse_pull_request",
    "غستاك_جيثوب_وتيلس_جلب_جيثوب_ريبو_اسم_ويث_ونير": "ghstack.github_utils.get_github_repo_name_with_owner",
    "غستاك_جيثوب_وتيلس_جلب_جيثوب_ريبو_معلومات": "ghstack.github_utils.get_github_repo_info",
    "غستاك_جيثوب_وتيلس_جيت_هوب_بول_ريكويست_بارامس": "ghstack.github_utils.GitHubPullRequestParams",
    "غستاك_جيثوب_وتيلس_جيت_هوب_ريبو_اسم_ويث_ونير": "ghstack.github_utils.GitHubRepoNameWithOwner",
    "غستاك_جيثوب_وتيلس_جيت_هوب_ريبو_معلومات": "ghstack.github_utils.GitHubRepoInfo",
    "غستاك_ديف_بول_ريكويست_ريسولفيد": "ghstack.diff.PullRequestResolved",
    "غستاك_ديف_بول_ريكويست_ريسولفيد_سيرتش": "ghstack.diff.PullRequestResolved.search",
    "غستاك_ديف_بول_ريكويست_ريسولفيد_ورل": "ghstack.diff.PullRequestResolved.url",
    "غستاك_ديف_ديف": "ghstack.diff.Diff",
    "غستاك_ديف_ري_بول_ريكويست_ريسولفيد": "ghstack.diff.re_pull_request_resolved",
    "غستاك_ديف_ري_بول_ريكويست_ريسولفيد_و_سب": "ghstack.diff.re_pull_request_resolved_w_sp",
    "غستاك_ذاكرة_مؤقتة_بوت": "ghstack.cache.put",
    "غستاك_ذاكرة_مؤقتة_جلب": "ghstack.cache.get",
    "غستاك_راج_جلب_ارجف": "ghstack.rage.get_argv",
    "غستاك_راج_جلب_ستاتوس": "ghstack.rage.get_status",
    "غستاك_راج_مين": "ghstack.rage.main",
    "غستاك_ستاتوس_ستريب_سكاتش": "ghstack.status.strip_sccache",
    "غستاك_ستاتوس_مين": "ghstack.status.main",
    "غستاك_سجل_مين": "ghstack.log.main",
    "غستاك_سوبميت_بر_برانتش_حالة": "ghstack.submit.PreBranchState",
    "غستاك_سوبميت_برانتش": "ghstack.submit.branch",
    "غستاك_سوبميت_برانتش_أساس": "ghstack.submit.branch_base",
    "غستاك_سوبميت_برانتش_التالي": "ghstack.submit.branch_next",
    "غستاك_سوبميت_برانتش_رأس": "ghstack.submit.branch_head",
    "غستاك_سوبميت_برانتش_وريج": "ghstack.submit.branch_orig",
    "غستاك_سوبميت_بوش_سبيك": "ghstack.submit.push_spec",
    "غستاك_سوبميت_ديف_ميتا": "ghstack.submit.DiffMeta",
    "غستاك_سوبميت_ديف_ويث_جيت_هوب_ميتاداتا": "ghstack.submit.DiffWithGitHubMetadata",
    "غستاك_سوبميت_ستارتس_ويث_بوليت": "ghstack.submit.starts_with_bullet",
    "غستاك_سوبميت_ستريب_مينتيونس": "ghstack.submit.strip_mentions",
    "غستاك_سوبميت_سوبميتير": "ghstack.submit.Submitter",
    "غستاك_سوبميت_سوبميتير_بارس_ريفس": "ghstack.submit.Submitter.parse_revs",
    "غستاك_سوبميت_سوبميتير_بروسيس_كوميت": "ghstack.submit.Submitter.process_commit",
    "غستاك_سوبميت_سوبميتير_بريبار_وبداتيس": "ghstack.submit.Submitter.prepare_updates",
    "غستاك_سوبميت_سوبميتير_بوش_وبداتيس": "ghstack.submit.Submitter.push_updates",
    "غستاك_سوبميت_سوبميتير_تشيك_ينفاريانتس_فور_ديف": "ghstack.submit.Submitter.check_invariants_for_diff",
    "غستاك_سوبميت_سوبميتير_شغّل": "ghstack.submit.Submitter.run",
    "غستاك_سوبميت_سوبميتير_فيتش": "ghstack.submit.Submitter.fetch",
    "غستاك_سوبميت_سوبميتير_يلابورات_ديف": "ghstack.submit.Submitter.elaborate_diff",
    "غستاك_سوبميت_سوبميتير_ينيتياليز": "ghstack.submit.Submitter.initialize",
    "غستاك_سوبميت_شغّل_بر_غستاك_هوك": "ghstack.submit.run_pre_ghstack_hook",
    "غستاك_سوبميت_غ_برانتش": "ghstack.submit.GhBranch",
    "غستاك_سوبميت_غ_برانتش_حدّث": "ghstack.submit.GhBranch.update",
    "غستاك_سوبميت_غ_برانتشيس": "ghstack.submit.GhBranches",
    "غستاك_سوبميت_غ_برانتشيس_إلى_قائمة": "ghstack.submit.GhBranches.to_list",
    "غستاك_سوبميت_غ_برانتشيس_امسح": "ghstack.submit.GhBranches.clear",
    "غستاك_سوبميت_غ_كوميت": "ghstack.submit.GhCommit",
    "غستاك_سوبميت_كل_برانتشيس": "ghstack.submit.all_branches",
    "غستاك_سوبميت_مين": "ghstack.submit.main",
    "غستاك_سيركليسي_ريل_ريل_سيركل_CI_يندبوينت": "ghstack.circleci_real.RealCircleCIEndpoint",
    "غستاك_سيركليسي_ريل_ريل_سيركل_CI_يندبوينت_ريست": "ghstack.circleci_real.RealCircleCIEndpoint.rest",
    "غستاك_سيركليسي_سيركل_CI_يندبوينت": "ghstack.circleci.CircleCIEndpoint",
    "غستاك_سيركليسي_سيركل_CI_يندبوينت_بوست": "ghstack.circleci.CircleCIEndpoint.post",
    "غستاك_سيركليسي_سيركل_CI_يندبوينت_جلب": "ghstack.circleci.CircleCIEndpoint.get",
    "غستاك_سيركليسي_سيركل_CI_يندبوينت_ريست": "ghstack.circleci.CircleCIEndpoint.rest",
    "غستاك_شيل_سجل_كوماند": "ghstack.shell.log_command",
    "غستاك_شيل_شيل": "ghstack.shell.Shell",
    "غستاك_شيل_شيل_ابسباث": "ghstack.shell.Shell.abspath",
    "غستاك_شيل_شيل_اجف": "ghstack.shell.Shell.ajf",
    "غستاك_شيل_شيل_اجيت": "ghstack.shell.Shell.agit",
    "غستاك_شيل_شيل_اش": "ghstack.shell.Shell.ash",
    "غستاك_شيل_شيل_افتح": "ghstack.shell.Shell.open",
    "غستاك_شيل_شيل_اهج": "ghstack.shell.Shell.ahg",
    "غستاك_شيل_شيل_تيست_تيك": "ghstack.shell.Shell.test_tick",
    "غستاك_شيل_شيل_كد": "ghstack.shell.Shell.cd",
    "غستاك_شيل_ميرج_ديكتس": "ghstack.shell.merge_dicts",
    "غستاك_فورينسيكس_ستريب_سكاتش": "ghstack.forensics.strip_sccache",
    "غستاك_فورينسيكس_مين": "ghstack.forensics.main",
    "غستاك_كلي_شغّل_اسينك": "ghstack.cli.run_async",
    "غستاك_كلي_شغّل_ويث_جيثوب": "ghstack.cli.run_with_github",
    "غستاك_كلي_كلي_كونتيكست": "ghstack.cli.cli_context",
    "غستاك_لاند_لوكوب_بر_إلى_وريج_ريف_اند_كلوسيد": "ghstack.land.lookup_pr_to_orig_ref_and_closed",
    "غستاك_لاند_مين": "ghstack.land.main",
    "غستاك_لوجس_دوّر": "ghstack.logs.rotate",
    "غستاك_لوجس_ريكورد_استثناء": "ghstack.logs.record_exception",
    "غستاك_لوجس_ريكورد_ستاتوس": "ghstack.logs.record_status",
    "غستاك_لوجس_فورماتير": "ghstack.logs.Formatter",
    "غستاك_لوجس_فورماتير_ريداكت": "ghstack.logs.Formatter.redact",
    "غستاك_لوجس_فورماتير_فورمات": "ghstack.logs.Formatter.format",
    "غستاك_لوجس_فورماتير_فورمات_ميساج": "ghstack.logs.Formatter.formatMessage",
    "غستاك_لوجس_ماناجير": "ghstack.logs.manager",
    "غستاك_لوجس_متري_تدفق_هاندلير": "ghstack.logs.MetricStreamHandler",
    "غستاك_لوجس_متري_تدفق_هاندلير_يميت": "ghstack.logs.MetricStreamHandler.emit",
    "غستاك_لوجس_متري_ملف_هاندلير": "ghstack.logs.MetricFileHandler",
    "غستاك_لوجس_متري_ملف_هاندلير_يميت": "ghstack.logs.MetricFileHandler.emit",
    "غستاك_لوجس_هاندلير_ميتريكس": "ghstack.logs.HandlerMetrics",
    "غستاك_لوجس_هاندلير_ميتريكس_ريكورد": "ghstack.logs.HandlerMetrics.record",
    "غستاك_ونلينك_مين": "ghstack.unlink.main",
}

GHSTACK_CONSTS = {
    "غستاك_إعداد_غستاكرك_PATH_VAR": "ghstack.config.GHSTACKRC_PATH_VAR",
    "غستاك_ديف_RAW_PULL_ريكويست_ريسولفيد": "ghstack.diff.RAW_PULL_REQUEST_RESOLVED",
    "غستاك_ذاكرة_مؤقتة_CACHE_SIZE": "ghstack.cache.CACHE_SIZE",
    "غستاك_ذاكرة_مؤقتة_كورينت_فيرسيون": "ghstack.cache.CURRENT_VERSION",
    "غستاك_سوبميت_STACK_هيدير": "ghstack.submit.STACK_HEADER",
    "غستاك_سوبميت_تشانج_ديسكريبتيون_برومبت": "ghstack.submit.CHANGE_DESCRIPTION_PROMPT",
    "غستاك_لوجس_تاريخ_ووقت_فورمات": "ghstack.logs.DATETIME_FORMAT",
}

IMPORT_MODULES = ['ghstack', 'ghstack.action', 'ghstack.async_script', 'ghstack.cache', 'ghstack.checkout', 'ghstack.cherry_pick', 'ghstack.circleci', 'ghstack.circleci_real', 'ghstack.cli', 'ghstack.config', 'ghstack.diff', 'ghstack.forensics', 'ghstack.git', 'ghstack.github', 'ghstack.github_real', 'ghstack.github_utils', 'ghstack.gpg_sign', 'ghstack.land', 'ghstack.log', 'ghstack.logs', 'ghstack.pull', 'ghstack.rage', 'ghstack.shell', 'ghstack.status', 'ghstack.submit', 'ghstack.sync', 'ghstack.trailers', 'ghstack.unlink']
IMPORT_CHECK = r"(?<![\w.])(?:ghstack)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GHSTACK_HELP = [
    "# ghstack - مكتبة ghstack للغة APL",
]

_GHSTACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ghstack_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GHSTACK_CONSTS:
        return GHSTACK_CONSTS[word]
    if word in GHSTACK_FUNCS:
        return GHSTACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GHSTACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GHSTACK_TOKEN.sub(_ghstack_replace, text)
