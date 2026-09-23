"""Behavioral regression tests; all mutations occur in automatically removed copies."""
import datetime as dt
import importlib.util
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('tutor_lint', SKILL / 'scripts/lint.py')
lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lint)
FIXTURE = SKILL / 'refs/examples/course-zh-econ'
NOTE = 'notes/quiz-01-opportunity-cost.md'
CHAPTER = 'chapters/01-opportunity-cost.md'


class CourseChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='zee-tutor-test-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'course'
        shutil.copytree(FIXTURE, self.root)
        self.initial_note = (self.root / NOTE).read_text()
        self.requiz_count = 0

    def read(self, rel):
        return (self.root / rel).read_text()

    def write(self, rel, text):
        (self.root / rel).write_text(text)

    def change(self, rel, old, new):
        text = self.read(rel)
        self.assertIn(old, text)
        self.write(rel, text.replace(old, new))

    def append(self, rel, text):
        self.write(rel, self.read(rel).rstrip() + '\n' + text + '\n')

    def findings(self, today=dt.date(2026, 7, 21)):
        return lint.audit(self.root, today=today)

    def clean(self):
        self.assertEqual([], [m for level, m in self.findings() if level == lint.ERR])

    def error(self, needle):
        messages = [m for level, m in self.findings() if level == lint.ERR]
        self.assertTrue(any(needle in m for m in messages), (needle, messages))

    def dashboard(self, score, when, maintenance=False, updated=None):
        lines = self.read('progress.md').splitlines()
        for i, line in enumerate(lines):
            if line.startswith('| 01 | 机会成本与权衡 |'):
                row = lint.cells(line)
                row[4] = f'{score}/5' if score is not None else '—'
                row[5], row[6] = ('—', str(when)) if maintenance else (str(when) if when else '—', '—')
                row[3] = '✅' if score is not None else '🔄'
                lines[i] = '| ' + ' | '.join(row) + ' |'
        self.write('progress.md', '\n'.join(lines) + '\n')
        if updated:
            self.write('progress.md', re.sub(r'^- 最后更新：.*$', f'- 最后更新： {updated}', self.read('progress.md'), flags=re.M))

    def initial_event(self, **updates):
        text = self.read('log.md')
        match = lint.META.search(text)
        event = json.loads(match.group(1))
        event.update(updates)
        self.write('log.md', text[:match.start()] + '<!-- zee-tutor: ' + json.dumps(event) + ' -->' + text[match.end():])

    def requiz(self, date, score=5, independent=True, transfer=True):
        self.requiz_count += 1
        rel = f'notes/quiz-01-opportunity-cost-requiz-{self.requiz_count:02d}.md'
        text = self.initial_note
        text = re.sub(r'^- 生成日期：.*$', f'- 生成日期： {date}', text, flags=re.M)
        text = re.sub(r'^- 作答日期：.*$', f'- 作答日期： {date}', text, flags=re.M)
        text = re.sub(r'^- 分数：.*$', f'- 分数： {score}/5', text, flags=re.M)
        text = text.replace('- 章节： [[chapters/01-opportunity-cost]]', '- 章节： [[chapters/01-opportunity-cost]]\n- 重测来源： [[notes/quiz-01-opportunity-cost]]')
        blocks = re.split(r'(?=^## Q\d+:)', text, flags=re.M)
        for i in range(1, len(blocks)):
            if i > score:
                blocks[i] = blocks[i].replace('**判定：** ✅ 正确', '**判定：** ❌ 错误')
                blocks[i] = blocks[i].replace('**思路反馈：**', '**思路反馈：** 需要重新检查选择的替代项。')
        text = ''.join(blocks)
        if not independent:
            text = text.replace('- 作答条件： 独立作答', '- 作答条件： 使用提示')
            text = text.replace('**提示与帮助：** 无', '**提示与帮助：** 使用提示', 1)
        if not transfer:
            text = text.replace('**迁移题：** 是', '**迁移题：** 否')
        self.write(rel, text)
        self.append('index.md', f'- [重测]({rel}) — 新题复习。分数：{score}/5。 *{date}*')
        event = {'event': 'requiz', 'chapter': 1, 'note': rel, 'score': score, 'policy': 'retrieval-v2', 'independent': independent, 'transfer': transfer and score == 5}
        self.append('log.md', f'- {date} — 重测完成：{rel}，{score}/5。 <!-- zee-tutor: {json.dumps(event)} -->')
        return rel

    def maintenance(self, date, result='pass', policy='retrieval-v2'):
        event = {'event': 'maintenance', 'chapter': 1, 'result': result, 'policy': policy}
        self.append('log.md', f'- {date} — 第01章维护复习。题1：解释成本；答：替代项价值。题2：新情景选择；答：比较后续净收益。 <!-- zee-tutor: {json.dumps(event)} -->')

    def test_complete_chinese_fixture(self):
        self.clean()

    def test_required_files_cannot_disappear(self):
        for name in ('syllabus.md', 'progress.md', 'index.md', 'log.md'):
            with self.subTest(name=name):
                text = self.read(name)
                (self.root / name).unlink()
                self.error(f'{name} is missing or empty')
                self.write(name, text)

    def test_empty_course_cannot_appear_consistent(self):
        for path in list(self.root.iterdir()):
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink()
        self.write('index.md', '# Index\n')
        self.write('log.md', '# Log\n')
        self.error('progress.md is missing')

    def test_missing_status_anchor_is_error(self):
        self.change('progress.md', '## 章节状态', '## 我的进度')
        self.error('missing the Chapter Status')

    def test_missing_status_column_is_error(self):
        self.change('progress.md', '| 下次复习 |', '| 下次安排 |')
        self.error('needs one Next Review column')

    def test_progress_chapter_ids_not_just_count(self):
        self.change('progress.md', '| 03 | 弹性', '| 04 | 弹性')
        self.error('do not match syllabus chapters')

    def test_duplicate_progress_chapter(self):
        self.change('progress.md', '| 03 | 弹性', '| 02 | 弹性')
        self.error('duplicate chapter 02')

    def test_read_count_is_recomputed(self):
        self.change('progress.md', '已读章节： 1/3', '已读章节： 3/3')
        self.error('Chapters completed should be 1/3')

    def test_invalid_date_is_reported_without_crash(self):
        self.change('progress.md', '2026-07-23', '2026-02-30')
        self.error('invalid or missing date')

    def test_invalid_log_date_is_reported_without_crash(self):
        self.change('log.md', '2026-07-20', '2026-02-30')
        self.error('invalid or missing date')

    def test_two_review_dates_are_rejected(self):
        self.change('progress.md', '| 2026-07-23 | — |', '| 2026-07-23 | 2026-08-23 |')
        self.error('both Next Review and Maintenance')

    def test_score_must_match_history(self):
        self.dashboard(0, '2026-07-23')
        self.error('Score disagrees with completed quiz history')

    def test_index_score_must_match_note(self):
        self.change('index.md', '5/5', '0/5')
        self.error('index.md Score disagrees')

    def test_malformed_dashboard_score(self):
        self.change('progress.md', '| 5/5 |', '| 6/5 |')
        self.error('invalid chapter score')

    def test_existing_chapter_wrong_slug_is_not_waived(self):
        self.append(CHAPTER, '[[chapters/01-wrong-slug]]')
        self.error('unresolved wiki-link')

    def test_alias_link_is_checked(self):
        self.append(CHAPTER, '[[chapters/01-wrong-slug|别名]]')
        self.error('unresolved wiki-link')

    def test_heading_link_is_checked(self):
        self.append(CHAPTER, '[[chapters/01-opportunity-cost#missing-heading]]')
        self.error('missing heading')

    def test_valid_heading_with_alias(self):
        self.append(CHAPTER, '## Extra Check\n\n[[chapters/01-opportunity-cost#extra-check|回顾]]')
        self.clean()

    def test_pending_planned_chapter_link_is_allowed(self):
        self.clean()

    def test_pending_chapter_slug_matches_declared_path(self):
        self.change(CHAPTER, '[[chapters/02-supply-and-demand]]', '[[chapters/02-wrong-name]]')
        self.error('planned chapter link disagrees')

    def test_external_relative_path_is_not_followed(self):
        self.append(CHAPTER, '[outside](../../outside.md)')
        self.error('escapes the course folder')

    def test_plain_filename_is_not_an_index_entry(self):
        self.write('index.md', re.sub(r'^.*\]\(chapters/01-opportunity-cost.md\).*$', '01-opportunity-cost.md is mentioned here.', self.read('index.md'), flags=re.M))
        self.error('no linked entry for chapters/01-opportunity-cost.md')

    def test_duplicate_chapter_file(self):
        shutil.copyfile(self.root / CHAPTER, self.root / 'chapters/01-copy.md')
        self.error('duplicate chapter number 01')

    def test_short_chapter_has_no_line_quota(self):
        self.write(CHAPTER, '# 机会成本\n\n## 例子\n\n两种互斥用途分别值 10 和 5，选择后者放弃 10。\n\n**小测试：** 为什么不能把互斥的替代用途相加？\n')
        self.clean()

    def test_fenced_questions_are_not_real_questions(self):
        self.append(NOTE, '```markdown\n## Q1: literal example\n[[chapters/09-not-a-link]]\n```')
        self.clean()

    def test_missing_question_fails(self):
        self.change(NOTE, '## Q5:', '## 第五题：')
        self.error('has 4 questions')

    def test_duplicate_question_number_fails(self):
        self.change(NOTE, '## Q5:', '## Q4:')
        self.error('sequential and unique')

    def test_no_kud_coverage_fails(self):
        self.write(NOTE, re.sub(r'\(KUD: (Know|Understand|Do)\)', '', self.read(NOTE)))
        self.error('at least 1 Know, 1 Understand, 1 Do')

    def test_missing_judgments_fails(self):
        self.change(NOTE, '**判定：** ✅ 正确', '**判定：** 待定')
        self.error('missing a completed judgment')

    def test_score_is_computed_from_judgments(self):
        self.write(NOTE, self.read(NOTE).replace('**判定：** ✅ 正确', '**判定：** ❌ 错误', 1))
        self.error('judgments give 4/5')

    def test_empty_submitted_answer_fails(self):
        self.write(NOTE, re.sub(r'(\*\*学习者回答：\*\*)[^\n]+', r'\1 pending', self.read(NOTE), count=1))
        self.error('no submitted learner answer')

    def test_missing_confidence_does_not_reduce_score(self):
        self.write(NOTE, re.sub(r'\*\*作答信心：\*\* (High|Medium|Low)', '**作答信心：** 未提供', self.read(NOTE)))
        self.clean()

    def test_unknown_confidence_can_be_unassessed(self):
        text = self.read(NOTE).split('## 信心校准')[0] + '## 信心校准\n\n未提供信心评分，本次未评估校准。\n'
        self.write(NOTE, text)
        self.clean()

    def test_in_progress_quiz_is_not_scored(self):
        text = self.read(NOTE)
        text = re.sub(r'^- 作答日期：.*$', '- 作答日期： 未完成', text, flags=re.M)
        text = text.replace('- 分数： 5/5', '- 分数： 待定').replace('- 状态： 已完成', '- 状态： 进行中')
        text = re.sub(r'\*\*判定：\*\* ✅ 正确', '**判定：** 待定', text)
        self.write(NOTE, text)
        self.write('log.md', '\n'.join(line for line in self.read('log.md').splitlines() if 'zee-tutor:' not in line) + '\n')
        self.dashboard(None, None)
        self.clean()

    def test_unfinished_requiz_preserves_previous_score(self):
        rel = 'notes/quiz-01-opportunity-cost-requiz-01.md'
        text = self.initial_note.replace('- 章节： [[chapters/01-opportunity-cost]]', '- 章节： [[chapters/01-opportunity-cost]]\n- 重测来源： [[notes/quiz-01-opportunity-cost]]')
        text = text.replace('- 作答日期： 2026-07-20', '- 作答日期： 未完成').replace('- 分数： 5/5', '- 分数： 待定').replace('- 状态： 已完成', '- 状态： 进行中')
        self.write(rel, text)
        self.append('index.md', f'- [重测]({rel}) — 待完成。')
        self.append('log.md', f'- 2026-07-20 — 生成 {rel}')
        self.clean()

    def test_diagnostic_does_not_schedule_a_chapter(self):
        rel = 'notes/diagnostic-01.md'
        text = self.initial_note.split('## Q4:')[0].replace('- 分数： 5/5', '- 分数： 3/3')
        self.write(rel, text)
        self.append('index.md', f'- [诊断]({rel}) — 3/3，从第02章开始。')
        event = {'event': 'diagnostic', 'note': rel, 'score': 3, 'total': 3, 'start_chapter': 2}
        self.append('log.md', '- 2026-07-20 — 诊断 3/3，从第02章开始。 <!-- zee-tutor: ' + json.dumps(event) + ' -->')
        self.clean()

    def test_legacy_diagnostic_log_is_not_a_quiz_event(self):
        self.append('log.md', '- 2026-07-20 — Diagnostic quiz: 5/5 — starting at Ch 02')
        self.clean()

    def test_zero_question_diagnostic_fails(self):
        rel = 'notes/diagnostic-01.md'
        self.write(rel, '# 诊断\n- 生成日期： 2026-07-20\n- 作答日期： 未完成\n- 分数： 待定\n')
        self.append('index.md', f'- [诊断]({rel}) — 初始诊断。')
        self.append('log.md', f'- 2026-07-20 — 生成 {rel}')
        self.error('has 0 questions')

    def test_diagnostic_denominator_is_actual_question_count(self):
        rel = 'notes/diagnostic-01.md'
        self.write(rel, self.initial_note.split('## Q4:')[0])
        self.append('index.md', f'- [诊断]({rel}) — 诊断。')
        self.append('log.md', f'- 2026-07-20 — 生成 {rel}')
        self.error('completed score must be x/3')

    def test_structured_metadata_must_parse(self):
        self.change('log.md', '"score":5', '"score":,')
        self.error('invalid JSON')

    def test_unknown_policy_is_not_guessed(self):
        self.initial_event(policy='imaginary-v3')
        self.error('must use policy retrieval-v2')

    def test_duplicate_completion_is_not_replayed(self):
        event_line = next(line for line in self.read('log.md').splitlines() if 'zee-tutor:' in line)
        self.append('log.md', event_line)
        self.error('duplicate completion events')

    def test_event_score_must_match_note(self):
        self.initial_event(score=4)
        self.error('score disagrees with')

    def test_missing_note_is_not_invented(self):
        self.initial_event(note='notes/quiz-01-missing.md')
        self.error('references a missing note')

    def test_independence_requires_recorded_conditions(self):
        self.change(NOTE, '- 作答条件： 独立作答', '- 作答条件： 看书作答')
        self.error('independent flag is not supported')

    def test_transfer_requires_a_correct_marked_item(self):
        self.change(NOTE, '**迁移题：** 是', '**迁移题：** 否')
        self.error('transfer flag needs')

    def test_initial_full_score_is_provisional(self):
        self.clean()
        self.dashboard(5, '2026-08-19', maintenance=True)
        self.error('expected Next Review=2026-07-23')

    def test_early_requiz_is_not_delayed_confirmation(self):
        self.requiz('2026-07-23')
        self.dashboard(5, '2026-07-30', updated='2026-07-23')
        self.clean()

    def test_delayed_independent_transfer_can_enter_maintenance(self):
        self.requiz('2026-07-27')
        self.dashboard(5, '2026-08-26', maintenance=True, updated='2026-07-27')
        self.clean()

    def test_same_day_requiz_does_not_establish_mastery(self):
        self.requiz('2026-07-20')
        self.dashboard(5, '2026-07-27', updated='2026-07-20')
        self.clean()

    def test_early_success_does_not_erase_earlier_qualifying_evidence(self):
        self.requiz('2026-07-23')
        self.requiz('2026-07-27')
        self.dashboard(5, '2026-08-26', maintenance=True, updated='2026-07-27')
        self.clean()

    def test_maintenance_requires_current_dashboard_timestamp(self):
        self.requiz('2026-07-27')
        self.maintenance('2026-08-26')
        self.dashboard(5, '2026-10-25', maintenance=True, updated='2026-07-27')
        self.error('Last updated precedes')

    def test_assisted_full_score_is_not_mastery(self):
        self.requiz('2026-07-27', independent=False)
        self.dashboard(5, '2026-08-03', updated='2026-07-27')
        self.clean()

    def test_nontransfer_full_score_is_not_mastery(self):
        self.requiz('2026-07-27', transfer=False)
        self.dashboard(5, '2026-08-03', updated='2026-07-27')
        self.clean()

    def test_low_score_returns_to_fast_review(self):
        self.requiz('2026-07-23', score=2)
        self.dashboard(2, '2026-07-24', updated='2026-07-23')
        self.clean()

    def test_repeat_four_score_intervals_expand(self):
        self.requiz('2026-07-23', score=4)
        self.requiz('2026-07-30', score=4)
        self.requiz('2026-08-13', score=4)
        self.dashboard(4, '2026-09-12', updated='2026-08-13')
        self.clean()

    def test_failure_resets_full_score_evidence(self):
        self.requiz('2026-07-23', score=2)
        self.requiz('2026-07-30', score=5)
        self.dashboard(5, '2026-08-06', updated='2026-07-30')
        self.clean()

    def test_legacy_schedule_is_preserved(self):
        self.write('log.md', lint.META.sub('', self.read('log.md')))
        self.dashboard(5, '2026-08-19', maintenance=True)
        self.clean()

    def test_legacy_full_score_is_not_new_mastery_evidence(self):
        self.write('log.md', lint.META.sub('', self.read('log.md')))
        self.requiz('2026-08-19')
        self.dashboard(5, '2026-08-26', updated='2026-08-19')
        self.clean()

    def test_maintenance_pass_updates_date(self):
        self.requiz('2026-07-27')
        self.maintenance('2026-08-26')
        self.dashboard(5, '2026-10-25', maintenance=True, updated='2026-08-26')
        self.clean()

    def test_maintenance_failure_restores_review(self):
        self.requiz('2026-07-27')
        self.maintenance('2026-08-26', result='fail')
        self.dashboard(5, '2026-08-29', updated='2026-08-26')
        self.clean()

    def test_premature_maintenance_is_invalid(self):
        self.maintenance('2026-07-23')
        self.dashboard(5, '2026-09-21', maintenance=True, updated='2026-07-23')
        self.error('without a preceding maintenance state')

    def test_legacy_maintenance_unknown_is_disclosed(self):
        self.write('log.md', lint.META.sub('', self.read('log.md')))
        self.append('log.md', '- 2026-08-19 — Maintenance review completed: Ch 01')
        self.dashboard(5, '2026-10-18', maintenance=True, updated='2026-08-19')
        self.clean()
        self.assertTrue(any(level == lint.WARN and 'cannot be verified' in message for level, message in self.findings()))

    def test_legacy_same_day_maintenance_respects_event_order(self):
        self.write('log.md', lint.META.sub('', self.read('log.md')))
        self.append('log.md', '- 2026-07-20 — Maintenance review: Ch 01 — fail')
        self.dashboard(5, '2026-07-27')
        self.clean()

    def test_due_date_includes_today_once(self):
        notices = [m for level, m in self.findings(dt.date(2026, 7, 23)) if level == lint.DUE]
        self.assertEqual(1, len(notices))
        self.assertFalse(any(level == lint.DUE for level, _ in self.findings(dt.date(2026, 7, 22))))

    def test_missing_kud_targets_fail(self):
        self.write('syllabus.md', re.sub(r'\*\*知道：\*\*\n(?:- .+\n)+', '', self.read('syllabus.md'), count=1))
        self.error('needs at least one Know target')

    def test_prerequisite_cycle_fails(self):
        self.change('syllabus.md', '**先修章节：** none', '**先修章节：** 第02章')
        self.error('prerequisite cycle')

    def test_unplanned_prerequisite_fails(self):
        self.change('syllabus.md', '**先修章节：** none', '**先修章节：** 第09章')
        self.error('unplanned prerequisites')


if __name__ == '__main__':
    unittest.main(verbosity=2)
