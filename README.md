Last updated: 2026-12-07

# مكتبة ghstack للغة APL

مكتبة ghstack للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ghstack`.

## التثبيت

```
عمار مكتبة تحميل ghstack
```

أو من داخل مشروعك:

```apl
استورد ghstack
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ghstack`، فلازم تكون متسطبة:

```
pip install ghstack
```

## الكلمات اللي بتضيفها

**144 عنصراً عربياً** (الدوال: 137، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `غستاك_إعداد_إعداد` | `ghstack.config.Config` | دالة |
| `غستاك_إعداد_اقرأ_إعداد` | `ghstack.config.read_config` | دالة |
| `غستاك_إعداد_جد_إعداد_مسار` | `ghstack.config.find_config_path` | دالة |
| `غستاك_إعداد_جلب_غ_كلي_كريدينتيالس` | `ghstack.config.get_gh_cli_credentials` | دالة |
| `غستاك_إعداد_جلب_مسار_فروم_ينف_فار` | `ghstack.config.get_path_from_env_var` | دالة |
| `غستاك_إعداد_حدّث_إعداد_خيار` | `ghstack.config.update_config_option` | دالة |
| `غستاك_إعداد_هل_غ_كلي_افيلابل` | `ghstack.config.is_gh_cli_available` | دالة |
| `غستاك_اسينك_سكريبت_شغّل_مسار` | `ghstack.async_script.run_path` | دالة |
| `غستاك_اسينك_سكريبت_مين` | `ghstack.async_script.main` | دالة |
| `غستاك_اكتيون_مين` | `ghstack.action.main` | دالة |
| `غستاك_بول_مين` | `ghstack.pull.main` | دالة |
| `غستاك_تريليرس_بارس_ميساج` | `ghstack.trailers.parse_message` | دالة |
| `غستاك_تريليرس_جد_تريلير_بلوك_بدء` | `ghstack.trailers.find_trailer_block_start` | دالة |
| `غستاك_تريليرس_هل_تريلير_بلوك` | `ghstack.trailers.is_trailer_block` | دالة |
| `غستاك_تريليرس_ينتيربريت_تريليرس` | `ghstack.trailers.interpret_trailers` | دالة |
| `غستاك_تزامن_مين` | `ghstack.sync.main` | دالة |
| `غستاك_تشيري_بيك_مين` | `ghstack.cherry_pick.main` | دالة |
| `غستاك_تشيكاوت_مين` | `ghstack.checkout.main` | دالة |
| `غستاك_جبج_سيجن_جبج_ارجس_يف_نيسيساري` | `ghstack.gpg_sign.gpg_args_if_necessary` | دالة |
| `غستاك_جيت_بارس_هيدير` | `ghstack.git.parse_header` | دالة |
| `غستاك_جيت_قسّم_هيدير` | `ghstack.git.split_header` | دالة |
| `غستاك_جيت_كوميت_هيدير` | `ghstack.git.CommitHeader` | دالة |
| `غستاك_جيت_كوميت_هيدير_اوثور` | `ghstack.git.CommitHeader.author` | دالة |
| `غستاك_جيت_كوميت_هيدير_اوثور_اسم` | `ghstack.git.CommitHeader.author_name` | دالة |
| `غستاك_جيت_كوميت_هيدير_اوثور_يميل` | `ghstack.git.CommitHeader.author_email` | دالة |
| `غستاك_جيت_كوميت_هيدير_بارينتس` | `ghstack.git.CommitHeader.parents` | دالة |
| `غستاك_جيت_كوميت_هيدير_باونداري` | `ghstack.git.CommitHeader.boundary` | دالة |
| `غستاك_جيت_كوميت_هيدير_تري` | `ghstack.git.CommitHeader.tree` | دالة |
| `غستاك_جيت_كوميت_هيدير_تيتل` | `ghstack.git.CommitHeader.title` | دالة |
| `غستاك_جيت_كوميت_هيدير_كوميت_مسج` | `ghstack.git.CommitHeader.commit_msg` | دالة |
| `غستاك_جيت_كوميت_هيدير_كوميت_يد` | `ghstack.git.CommitHeader.commit_id` | دالة |
| `غستاك_جيت_كونفيرت_هيدير` | `ghstack.git.convert_header` | دالة |
| `غستاك_جيثوب_جيت_هوب_يندبوينت` | `ghstack.github.GitHubEndpoint` | دالة |
| `غستاك_جيثوب_جيت_هوب_يندبوينت_اباتش` | `ghstack.github.GitHubEndpoint.apatch` | دالة |
| `غستاك_جيثوب_جيت_هوب_يندبوينت_ابوست` | `ghstack.github.GitHubEndpoint.apost` | دالة |
| `غستاك_جيثوب_جيت_هوب_يندبوينت_اجيت` | `ghstack.github.GitHubEndpoint.aget` | دالة |
| `غستاك_جيثوب_جيت_هوب_يندبوينت_اريست` | `ghstack.github.GitHubEndpoint.arest` | دالة |
| `غستاك_جيثوب_جيت_هوب_يندبوينت_بوش_هوك` | `ghstack.github.GitHubEndpoint.push_hook` | دالة |
| `غستاك_جيثوب_جيت_هوب_يندبوينت_جرافقل` | `ghstack.github.GitHubEndpoint.graphql` | دالة |
| `غستاك_جيثوب_جيت_هوب_يندبوينت_جلب_رأس_ريف` | `ghstack.github.GitHubEndpoint.get_head_ref` | دالة |
| `غستاك_جيثوب_جيت_هوب_يندبوينت_نوتيفي_ميرجيد` | `ghstack.github.GitHubEndpoint.notify_merged` | دالة |
| `غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت` | `ghstack.github_real.RealGitHubEndpoint` | دالة |
| `غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت_اريست` | `ghstack.github_real.RealGitHubEndpoint.arest` | دالة |
| `غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت_اكلوس` | `ghstack.github_real.RealGitHubEndpoint.aclose` | دالة |
| `غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت_بوش_هوك` | `ghstack.github_real.RealGitHubEndpoint.push_hook` | دالة |
| `غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت_جرافقل` | `ghstack.github_real.RealGitHubEndpoint.graphql` | دالة |
| `غستاك_جيثوب_ريل_ريل_جيت_هوب_يندبوينت_جلب_رأس_ريف` | `ghstack.github_real.RealGitHubEndpoint.get_head_ref` | دالة |
| `غستاك_جيثوب_نوت_فاوند_خطأ` | `ghstack.github.NotFoundError` | دالة |
| `غستاك_جيثوب_وتيلس_بارس_بول_ريكويست` | `ghstack.github_utils.parse_pull_request` | دالة |
| `غستاك_جيثوب_وتيلس_جلب_جيثوب_ريبو_اسم_ويث_ونير` | `ghstack.github_utils.get_github_repo_name_with_owner` | دالة |
| `غستاك_جيثوب_وتيلس_جلب_جيثوب_ريبو_معلومات` | `ghstack.github_utils.get_github_repo_info` | دالة |
| `غستاك_جيثوب_وتيلس_جيت_هوب_بول_ريكويست_بارامس` | `ghstack.github_utils.GitHubPullRequestParams` | دالة |
| `غستاك_جيثوب_وتيلس_جيت_هوب_ريبو_اسم_ويث_ونير` | `ghstack.github_utils.GitHubRepoNameWithOwner` | دالة |
| `غستاك_جيثوب_وتيلس_جيت_هوب_ريبو_معلومات` | `ghstack.github_utils.GitHubRepoInfo` | دالة |
| `غستاك_ديف_بول_ريكويست_ريسولفيد` | `ghstack.diff.PullRequestResolved` | دالة |
| `غستاك_ديف_بول_ريكويست_ريسولفيد_سيرتش` | `ghstack.diff.PullRequestResolved.search` | دالة |
| `غستاك_ديف_بول_ريكويست_ريسولفيد_ورل` | `ghstack.diff.PullRequestResolved.url` | دالة |
| `غستاك_ديف_ديف` | `ghstack.diff.Diff` | دالة |
| `غستاك_ديف_ري_بول_ريكويست_ريسولفيد` | `ghstack.diff.re_pull_request_resolved` | دالة |
| `غستاك_ديف_ري_بول_ريكويست_ريسولفيد_و_سب` | `ghstack.diff.re_pull_request_resolved_w_sp` | دالة |
| `غستاك_ذاكرة_مؤقتة_بوت` | `ghstack.cache.put` | دالة |
| `غستاك_ذاكرة_مؤقتة_جلب` | `ghstack.cache.get` | دالة |
| `غستاك_راج_جلب_ارجف` | `ghstack.rage.get_argv` | دالة |
| `غستاك_راج_جلب_ستاتوس` | `ghstack.rage.get_status` | دالة |
| `غستاك_راج_مين` | `ghstack.rage.main` | دالة |
| `غستاك_ستاتوس_ستريب_سكاتش` | `ghstack.status.strip_sccache` | دالة |
| `غستاك_ستاتوس_مين` | `ghstack.status.main` | دالة |
| `غستاك_سجل_مين` | `ghstack.log.main` | دالة |
| `غستاك_سوبميت_بر_برانتش_حالة` | `ghstack.submit.PreBranchState` | دالة |
| `غستاك_سوبميت_برانتش` | `ghstack.submit.branch` | دالة |
| `غستاك_سوبميت_برانتش_أساس` | `ghstack.submit.branch_base` | دالة |
| `غستاك_سوبميت_برانتش_التالي` | `ghstack.submit.branch_next` | دالة |
| `غستاك_سوبميت_برانتش_رأس` | `ghstack.submit.branch_head` | دالة |
| `غستاك_سوبميت_برانتش_وريج` | `ghstack.submit.branch_orig` | دالة |
| `غستاك_سوبميت_بوش_سبيك` | `ghstack.submit.push_spec` | دالة |
| `غستاك_سوبميت_ديف_ميتا` | `ghstack.submit.DiffMeta` | دالة |
| `غستاك_سوبميت_ديف_ويث_جيت_هوب_ميتاداتا` | `ghstack.submit.DiffWithGitHubMetadata` | دالة |
| `غستاك_سوبميت_ستارتس_ويث_بوليت` | `ghstack.submit.starts_with_bullet` | دالة |
| `غستاك_سوبميت_ستريب_مينتيونس` | `ghstack.submit.strip_mentions` | دالة |
| `غستاك_سوبميت_سوبميتير` | `ghstack.submit.Submitter` | دالة |
| `غستاك_سوبميت_سوبميتير_بارس_ريفس` | `ghstack.submit.Submitter.parse_revs` | دالة |
| `غستاك_سوبميت_سوبميتير_بروسيس_كوميت` | `ghstack.submit.Submitter.process_commit` | دالة |
| `غستاك_سوبميت_سوبميتير_بريبار_وبداتيس` | `ghstack.submit.Submitter.prepare_updates` | دالة |
| `غستاك_سوبميت_سوبميتير_بوش_وبداتيس` | `ghstack.submit.Submitter.push_updates` | دالة |
| `غستاك_سوبميت_سوبميتير_تشيك_ينفاريانتس_فور_ديف` | `ghstack.submit.Submitter.check_invariants_for_diff` | دالة |
| `غستاك_سوبميت_سوبميتير_شغّل` | `ghstack.submit.Submitter.run` | دالة |
| `غستاك_سوبميت_سوبميتير_فيتش` | `ghstack.submit.Submitter.fetch` | دالة |
| `غستاك_سوبميت_سوبميتير_يلابورات_ديف` | `ghstack.submit.Submitter.elaborate_diff` | دالة |
| `غستاك_سوبميت_سوبميتير_ينيتياليز` | `ghstack.submit.Submitter.initialize` | دالة |
| `غستاك_سوبميت_شغّل_بر_غستاك_هوك` | `ghstack.submit.run_pre_ghstack_hook` | دالة |
| `غستاك_سوبميت_غ_برانتش` | `ghstack.submit.GhBranch` | دالة |
| `غستاك_سوبميت_غ_برانتش_حدّث` | `ghstack.submit.GhBranch.update` | دالة |
| `غستاك_سوبميت_غ_برانتشيس` | `ghstack.submit.GhBranches` | دالة |
| `غستاك_سوبميت_غ_برانتشيس_إلى_قائمة` | `ghstack.submit.GhBranches.to_list` | دالة |
| `غستاك_سوبميت_غ_برانتشيس_امسح` | `ghstack.submit.GhBranches.clear` | دالة |
| `غستاك_سوبميت_غ_كوميت` | `ghstack.submit.GhCommit` | دالة |
| `غستاك_سوبميت_كل_برانتشيس` | `ghstack.submit.all_branches` | دالة |
| `غستاك_سوبميت_مين` | `ghstack.submit.main` | دالة |
| `غستاك_سيركليسي_ريل_ريل_سيركل_CI_يندبوينت` | `ghstack.circleci_real.RealCircleCIEndpoint` | دالة |
| `غستاك_سيركليسي_ريل_ريل_سيركل_CI_يندبوينت_ريست` | `ghstack.circleci_real.RealCircleCIEndpoint.rest` | دالة |
| `غستاك_سيركليسي_سيركل_CI_يندبوينت` | `ghstack.circleci.CircleCIEndpoint` | دالة |
| `غستاك_سيركليسي_سيركل_CI_يندبوينت_بوست` | `ghstack.circleci.CircleCIEndpoint.post` | دالة |
| `غستاك_سيركليسي_سيركل_CI_يندبوينت_جلب` | `ghstack.circleci.CircleCIEndpoint.get` | دالة |
| `غستاك_سيركليسي_سيركل_CI_يندبوينت_ريست` | `ghstack.circleci.CircleCIEndpoint.rest` | دالة |
| `غستاك_شيل_سجل_كوماند` | `ghstack.shell.log_command` | دالة |
| `غستاك_شيل_شيل` | `ghstack.shell.Shell` | دالة |
| `غستاك_شيل_شيل_ابسباث` | `ghstack.shell.Shell.abspath` | دالة |
| `غستاك_شيل_شيل_اجف` | `ghstack.shell.Shell.ajf` | دالة |
| `غستاك_شيل_شيل_اجيت` | `ghstack.shell.Shell.agit` | دالة |
| `غستاك_شيل_شيل_اش` | `ghstack.shell.Shell.ash` | دالة |
| `غستاك_شيل_شيل_افتح` | `ghstack.shell.Shell.open` | دالة |
| `غستاك_شيل_شيل_اهج` | `ghstack.shell.Shell.ahg` | دالة |
| `غستاك_شيل_شيل_تيست_تيك` | `ghstack.shell.Shell.test_tick` | دالة |
| `غستاك_شيل_شيل_كد` | `ghstack.shell.Shell.cd` | دالة |
| `غستاك_شيل_ميرج_ديكتس` | `ghstack.shell.merge_dicts` | دالة |
| `غستاك_فورينسيكس_ستريب_سكاتش` | `ghstack.forensics.strip_sccache` | دالة |
| `غستاك_فورينسيكس_مين` | `ghstack.forensics.main` | دالة |
| `غستاك_كلي_شغّل_اسينك` | `ghstack.cli.run_async` | دالة |
| `غستاك_كلي_شغّل_ويث_جيثوب` | `ghstack.cli.run_with_github` | دالة |
| `غستاك_كلي_كلي_كونتيكست` | `ghstack.cli.cli_context` | دالة |
| `غستاك_لاند_لوكوب_بر_إلى_وريج_ريف_اند_كلوسيد` | `ghstack.land.lookup_pr_to_orig_ref_and_closed` | دالة |
| `غستاك_لاند_مين` | `ghstack.land.main` | دالة |
| `غستاك_لوجس_دوّر` | `ghstack.logs.rotate` | دالة |
| `غستاك_لوجس_ريكورد_استثناء` | `ghstack.logs.record_exception` | دالة |
| `غستاك_لوجس_ريكورد_ستاتوس` | `ghstack.logs.record_status` | دالة |
| `غستاك_لوجس_فورماتير` | `ghstack.logs.Formatter` | دالة |
| `غستاك_لوجس_فورماتير_ريداكت` | `ghstack.logs.Formatter.redact` | دالة |
| `غستاك_لوجس_فورماتير_فورمات` | `ghstack.logs.Formatter.format` | دالة |
| `غستاك_لوجس_فورماتير_فورمات_ميساج` | `ghstack.logs.Formatter.formatMessage` | دالة |
| `غستاك_لوجس_ماناجير` | `ghstack.logs.manager` | دالة |
| `غستاك_لوجس_متري_تدفق_هاندلير` | `ghstack.logs.MetricStreamHandler` | دالة |
| `غستاك_لوجس_متري_تدفق_هاندلير_يميت` | `ghstack.logs.MetricStreamHandler.emit` | دالة |
| `غستاك_لوجس_متري_ملف_هاندلير` | `ghstack.logs.MetricFileHandler` | دالة |
| `غستاك_لوجس_متري_ملف_هاندلير_يميت` | `ghstack.logs.MetricFileHandler.emit` | دالة |
| `غستاك_لوجس_هاندلير_ميتريكس` | `ghstack.logs.HandlerMetrics` | دالة |
| `غستاك_لوجس_هاندلير_ميتريكس_ريكورد` | `ghstack.logs.HandlerMetrics.record` | دالة |
| `غستاك_ونلينك_مين` | `ghstack.unlink.main` | دالة |
| `غستاك_إعداد_غستاكرك_PATH_VAR` | `ghstack.config.GHSTACKRC_PATH_VAR` | ثابت |
| `غستاك_ديف_RAW_PULL_ريكويست_ريسولفيد` | `ghstack.diff.RAW_PULL_REQUEST_RESOLVED` | ثابت |
| `غستاك_ذاكرة_مؤقتة_CACHE_SIZE` | `ghstack.cache.CACHE_SIZE` | ثابت |
| `غستاك_ذاكرة_مؤقتة_كورينت_فيرسيون` | `ghstack.cache.CURRENT_VERSION` | ثابت |
| `غستاك_سوبميت_STACK_هيدير` | `ghstack.submit.STACK_HEADER` | ثابت |
| `غستاك_سوبميت_تشانج_ديسكريبتيون_برومبت` | `ghstack.submit.CHANGE_DESCRIPTION_PROMPT` | ثابت |
| `غستاك_لوجس_تاريخ_ووقت_فورمات` | `ghstack.logs.DATETIME_FORMAT` | ثابت |
