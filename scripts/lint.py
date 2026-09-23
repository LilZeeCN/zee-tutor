#!/usr/bin/env python3
"""Read-only consistency checks for a zee-tutor course (Python 3.10+).

Usage: python3 lint.py COURSE_FOLDER
Exit 0: no errors (notices may remain); 1: inconsistent records; 2: setup error.
Checks structure, links, assessment arithmetic/history, and review dates.
Factual accuracy, rubric quality, and actual mastery still need tutor review.
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ERR, WARN, DUE = 'ERROR', 'WARN', 'DUE'
CH_HEAD = re.compile(r'^###\s+(?:Ch\s*(\d+)|第\s*(\d+)\s*章)\s*[:：]', re.M)
Q_HEAD = re.compile(r'^##\s+Q(\d+)\s*[:：]', re.M)
EVENT = re.compile(r'^-\s+(\d{4}-\d{2}-\d{2})\s*[—–-]{1,2}\s*(.*)$', re.M)
META = re.compile(r'<!--\s*zee-tutor:\s*(.*?)\s*-->', re.S)
EMPTY = {'', '—', '-', 'pending', '待定', '待作答', 'not taken', '未完成', '未作答', 'not started', '尚未开始'}
FIELDS = {
    'chapter': ('Chapter', '章节'), 'generated': ('Date generated', '生成日期'),
    'taken': ('Date taken', '作答日期'), 'score': ('Score', '分数'),
    'status': ('Status', '状态'), 'conditions': ('Conditions', '作答条件'),
    'requiz_of': ('Re-quiz of', '重测来源'),
    'question': ('Question', '题目'), 'expected': ('Expected answer', '参考答案'),
    'answer': ('Learner answer', '学习者回答'), 'judgment': ('Judgment', '判定'),
    'concepts': ('Concepts tested', '考查概念'), 'type': ('Type', '题型'),
    'confidence': ('Learner confidence', '作答信心'),
    'assistance': ('Assistance', '提示与帮助'), 'transfer': ('Transfer', '迁移题'),
    'note': ('Note', '反馈'), 'process': ('Process note', '思路反馈'),
}
STATUS_COLUMNS = {
    'read': ('Read', '已读'), 'quiz': ('Quiz', '测验'), 'score': ('Score', '分数'),
    'nr': ('Next Review', '下次复习'), 'maint': ('Maintenance', '维护'),
}


def unfenced(text):
    """Ignore literal examples when parsing document structure and links."""
    lines, fence = [], None
    for line in text.splitlines():
        marker = re.match(r'^\s*(`{3,}|~{3,})', line)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            lines.append(' ' * len(line))
        else:
            lines.append(line if fence is None else ' ' * len(line))
    return '\n'.join(lines)


def field(text, names, bold=False):
    labels = '|'.join(re.escape(x) for x in names)
    if bold:
        pattern = rf'^\*\*(?:{labels})[:：]\*\*[ \t]*(.*?)(?=^\*\*[^\n]+?[:：]\*\*|^---\s*$|^##\s|\Z)'
        match = re.search(pattern, text, re.M | re.S)
    else:
        match = re.search(rf'^-\s+(?:{labels})[:：][ \t]*(.*?)\s*$', text, re.M)
    return match.group(1).strip() if match else None


def chapter_blocks(text):
    clean = unfenced(text)
    heads = list(CH_HEAD.finditer(clean))
    return [(int(m.group(1) or m.group(2)), clean[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(clean)])
            for i, m in enumerate(heads)]


def list_count(block, labels):
    match = re.search(rf'^\*\*(?:{"|".join(labels)})[:：]\*\*\s*\n((?:[ \t]*- .+\n?)+)', block, re.M)
    return len(re.findall(r'^\s*- ', match.group(1), re.M)) if match else 0


def cells(line):
    return [x.strip() for x in re.split(r'(?<!\\)\|', line.strip().strip('|'))]


def fraction(value):
    match = re.fullmatch(r'\s*(\d+)\s*/\s*(\d+)\s*', value or '')
    return (int(match.group(1)), int(match.group(2))) if match else None


def links(text, wiki=False):
    text = META.sub('', unfenced(text))
    if wiki:
        return [x.split('|', 1)[0].strip() for x in re.findall(r'\[\[([^\]\n]+)\]\]', text)]
    return [x.strip().strip('<>') for x in re.findall(r'(?<!!)\[[^\]\n]*\]\(([^\s)]+)(?:\s+"[^"]*")?\)', text)]


def anchor_ids(text):
    found, counts = set(), {}
    for title in re.findall(r'^#{1,6}\s+(.+?)\s*#*$', unfenced(text), re.M):
        title = re.sub(r'<[^>]+>', '', title).lower().replace('`', '')
        slug = re.sub(r'[^\w\s-]', '', title).replace(' ', '-')
        n = counts.get(slug, 0)
        found.add(slug if n == 0 else f'{slug}-{n}')
        counts[slug] = n + 1
    found.update(re.findall(r'(?:id|name)=["\']([^"\']+)["\']', text))
    return found


def audit(root, today=None):
    root = Path(root).resolve()
    today = today or dt.date.today()
    findings = []

    def add(level, message):
        item = (level, message)
        if item not in findings:
            findings.append(item)

    def read(path):
        try:
            return path.read_text(encoding='utf-8')
        except (OSError, UnicodeError) as exc:
            add(ERR, f'{path.relative_to(root)} cannot be read: {exc.__class__.__name__}')
            return ''

    def date(value, where, optional=False):
        if optional and (value is None or value.lower() in EMPTY):
            return None
        try:
            return dt.date.fromisoformat(value or '')
        except ValueError:
            add(ERR, f'{where}: invalid or missing date {value!r}')
            return None

    docs = {}
    for name in ('index.md', 'log.md', 'progress.md', 'syllabus.md'):
        p = root / name
        docs[name] = read(p) if p.is_file() else ''
        if not docs[name].strip():
            add(ERR, f'{name} is missing or empty')
    index, log, progress, syllabus = (docs[x] for x in ('index.md', 'log.md', 'progress.md', 'syllabus.md'))
    content = []
    for sub in ('chapters', 'notes'):
        if (root / sub).is_dir():
            content.extend(sorted((root / sub).glob('*.md')))
    packages = []
    for sub, prefix in (('labs', 'lab'), ('projects', 'proj')):
        for directory in sorted((root / sub).iterdir()) if (root / sub).is_dir() else []:
            if not directory.is_dir():
                continue
            if not re.fullmatch(rf'{prefix}-\d{{2}}-[a-z0-9]+(?:-[a-z0-9]+)*', directory.name):
                add(ERR, f'{directory.relative_to(root)} has invalid {prefix}-NN-slug naming')
            if not (directory / 'README.md').is_file():
                add(ERR, f'{directory.relative_to(root)}/README.md is missing')
            else:
                packages.append(directory / 'README.md')
    texts = {p: read(p) for p in content + packages}

    # Syllabus identifiers and prerequisite graph.
    blocks = chapter_blocks(syllabus)
    planned, planned_paths, prerequisites = set(), {}, {}
    if not blocks:
        add(ERR, 'syllabus.md has no chapter roadmap (use ### Ch NN: or ### 第NN章：)')
    for number, block in blocks:
        if number in planned:
            add(ERR, f'syllabus.md has duplicate chapter number {number:02d}')
        planned.add(number)
        path_match = re.search(r'^\*\*(?:File|文件)[:：]\*\*\s*`?([^`\s]+)', block, re.M)
        if path_match:
            rel = path_match.group(1)
            if not re.fullmatch(rf'chapters/{number:02d}-[a-z0-9]+(?:-[a-z0-9]+)*\.md', rel):
                add(ERR, f'syllabus.md chapter {number:02d} has an invalid File path')
            planned_paths[number] = rel
        for key, labels in (('Know', ('Know', '知道')), ('Understand', ('Understand', '理解')), ('Do', ('Do', '会做'))):
            if not list_count(block, labels):
                add(ERR, f'syllabus.md chapter {number:02d} needs at least one {key} target')
        pre = re.search(r'^\*\*(?:Prerequisites|先修章节)[:：]\*\*\s*(.*)$', block, re.M)
        if pre is None:
            add(ERR, f'syllabus.md chapter {number:02d} is missing Prerequisites')
            prerequisites[number] = set()
        else:
            prerequisites[number] = {int(a or b or c) for a, b, c in re.findall(r'Ch\s*(\d+)|第\s*(\d+)\s*章|chapters/(\d+)-', pre.group(1))}
    for ch, deps in prerequisites.items():
        if deps - planned:
            add(ERR, f'syllabus.md chapter {ch:02d} has unplanned prerequisites {sorted(deps - planned)}')
    done, active = set(), set()

    def walk(ch):
        if ch in active:
            add(ERR, f'syllabus.md has a prerequisite cycle at chapter {ch:02d}')
            return
        if ch in done:
            return
        active.add(ch)
        for dependency in prerequisites.get(ch, set()) & planned:
            walk(dependency)
        active.remove(ch)
        done.add(ch)
    for ch in planned:
        walk(ch)
    total = field(syllabus, ('Total chapters', '总章节数', '章节总数'))
    if total is not None and (not total.isdigit() or int(total) != len(planned)):
        add(ERR, 'syllabus.md Total chapters does not match its chapter roadmap')

    chapters = {}
    for p in [p for p in content if p.parent.name == 'chapters']:
        match = re.fullmatch(r'(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md', p.name)
        if not match:
            add(ERR, f'chapters/{p.name} does not match NN-slug.md naming')
            continue
        number = int(match.group(1))
        if number in chapters:
            add(ERR, f'duplicate chapter number {number:02d}: {chapters[number].name} and {p.name}')
        chapters[number] = p
        if number not in planned:
            add(ERR, f'chapters/{p.name} is not in syllabus.md')
        if number in planned_paths and planned_paths[number] != p.relative_to(root).as_posix():
            add(ERR, f'chapters/{p.name} disagrees with the syllabus File path')
        if not texts[p].strip():
            add(ERR, f'chapters/{p.name} is empty')
        elif not re.search(r'\*\*(?:Quick check|小测试)[:：]\*\*', texts[p]):
            add(WARN, f'chapters/{p.name} has no marked retrieval check; review its learning-target coverage')

    # Link resolution, including aliases and anchors; never waive a wrong existing slug.
    def resolve(link, source, wiki=False):
        parts = urlsplit(link)
        if parts.scheme or parts.netloc or link.startswith('/'):
            return None
        raw, _, fragment = unquote(link).partition('#')
        p = ((root if wiki else source.parent) / raw).resolve() if raw else source
        if not p.is_relative_to(root):
            add(ERR, f'{source.relative_to(root)} link escapes the course folder: {link}')
            return None
        if wiki and p.suffix != '.md':
            p = p.with_suffix('.md')
        if not p.is_file():
            match = re.fullmatch(r'chapters/(\d{2})-[a-z0-9]+(?:-[a-z0-9]+)*\.md', p.relative_to(root).as_posix())
            number = int(match.group(1)) if match else None
            if wiki and number in planned and number not in chapters:
                expected = planned_paths.get(number)
                if expected and expected != p.relative_to(root).as_posix():
                    add(ERR, f'{source.relative_to(root)} planned chapter link disagrees with syllabus: {link}')
                elif not expected:
                    add(WARN, f'{source.relative_to(root)} links to planned chapter {number:02d}; its exact File path is not yet declared')
                return None
            add(ERR, f'{source.relative_to(root)} has unresolved {"wiki-" if wiki else ""}link: {link}')
            return None
        if fragment and p.suffix == '.md' and fragment not in anchor_ids(texts.get(p, docs.get(p.name, '') if p.parent == root else '') or read(p)):
            add(ERR, f'{source.relative_to(root)} links to missing heading: {link}')
        return p

    indexed = set()
    for link in links(index):
        target = resolve(link, root / 'index.md')
        if target:
            indexed.add(target)
    for p in content + packages:
        if p.resolve() not in indexed:
            add(ERR, f'index.md has no linked entry for {p.relative_to(root)}')
        rel = p.relative_to(root).as_posix()
        log_key = p.parent.name if p.name == 'README.md' else p.name
        if rel not in log and log_key not in log:
            add(ERR, f'log.md has no entry mentioning {rel}')
        for link in links(texts[p], wiki=True):
            resolve(link, p, wiki=True)
        for link in links(texts[p]):
            resolve(link, p)

    # Dashboard schema must parse, including an explicitly present empty initial table.
    rows = {}
    status = re.search(r'^##\s+(?:Chapter Status|章节状态)\s*$(.*?)(?=^##\s|\Z)', unfenced(progress), re.M | re.S)
    if not status:
        add(ERR, 'progress.md is missing the Chapter Status / 章节状态 section')
    else:
        table = [cells(line) for line in status.group(1).splitlines() if line.strip().startswith('|')]
        headers = table[0] if table else []
        positions = {}
        for key, aliases in STATUS_COLUMNS.items():
            hits = [i for i, name in enumerate(headers) if name in aliases]
            if len(hits) != 1:
                add(ERR, f'progress.md Chapter Status needs one {aliases[0]} column')
            else:
                positions[key] = hits[0]
        for values in table[1:]:
            if all(re.fullmatch(r'[-: ]*', v) for v in values):
                continue
            if len(values) != len(headers) or not values[0].isdigit():
                add(ERR, 'progress.md has a malformed Chapter Status row')
                continue
            ch = int(values[0])
            if ch in rows:
                add(ERR, f'progress.md has duplicate chapter {ch:02d}')
            row = {key: values[pos] for key, pos in positions.items()}
            row['nr'] = date(row.get('nr'), f'Ch {ch:02d} Next Review', optional=True)
            row['maint'] = date(row.get('maint'), f'Ch {ch:02d} Maintenance', optional=True)
            if row['nr'] and row['maint']:
                add(ERR, f'Ch {ch:02d} has both Next Review and Maintenance')
            value = row.get('score')
            row['score'] = fraction(value)
            if value and value.lower() not in EMPTY and (not row['score'] or row['score'][1] != 5 or not 0 <= row['score'][0] <= 5):
                add(ERR, f'Ch {ch:02d} has an invalid chapter score {value!r}')
            rows[ch] = row
    if set(rows) != planned:
        add(ERR, f'progress.md chapters {sorted(rows)} do not match syllabus chapters {sorted(planned)}')
    count = fraction(field(progress, ('Chapters completed', '已读章节')))
    read_count = sum('✅' in row.get('read', '') for row in rows.values())
    if count != (read_count, len(planned)):
        add(ERR, f'progress.md Chapters completed should be {read_count}/{len(planned)}')
    updated = date(field(progress, ('Last updated', '最后更新')), 'progress.md Last updated')
    for ch, row in rows.items():
        for key, label in (('nr', 'Next Review'), ('maint', 'Maintenance')):
            if row[key] and row[key] <= today:
                add(DUE, f'Ch {ch:02d} {label} is due: {row[key]}')

    # Assessment records. In-progress notes preserve answers without recording a score.
    assessments = {}
    for p in [p for p in content if p.parent.name == 'notes']:
        rel, text = p.relative_to(root).as_posix(), texts[p]
        quiz = re.fullmatch(r'quiz-(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*?)(?:-requiz-(\d{2}))?\.md', p.name)
        diagnostic = re.fullmatch(r'diagnostic-\d{2}\.md', p.name)
        if re.fullmatch(r'review-interleaved-\d{2}\.md', p.name):
            continue
        if not quiz and not diagnostic:
            add(ERR, f'{rel} matches no assessment naming convention')
            continue
        heads = list(Q_HEAD.finditer(unfenced(text)))
        # unfenced preserves character offsets so headings inside code remain literal.
        raw_heads = heads
        expected_n = 5 if quiz else len(heads)
        if quiz and len(heads) != 5 or diagnostic and not 3 <= len(heads) <= 5:
            add(ERR, f'{rel} has {len(heads)} questions; expected {"5" if quiz else "3–5"}')
        if [int(m.group(1)) for m in heads] != list(range(1, expected_n + 1)):
            add(ERR, f'{rel} question numbers must be sequential and unique')
        header = text[:raw_heads[0].start()] if raw_heads else text
        values = {key: field(header, aliases) for key, aliases in FIELDS.items() if key in ('chapter', 'taken', 'score', 'generated', 'status', 'conditions', 'requiz_of')}
        score = fraction(values['score'])
        completed = score is not None or (values['taken'] is not None and values['taken'].lower() not in EMPTY) or values['status'] in ('completed', '已完成')
        generated = date(values['generated'], f'{rel} Date generated')
        taken = date(values['taken'], f'{rel} Date taken', optional=not completed)
        if values['score'] is None or (score is None and values['score'].lower() not in EMPTY):
            add(ERR, f'{rel} needs a valid Score or pending')
        if completed and (not score or score[1] != expected_n or not 0 <= score[0] <= expected_n):
            add(ERR, f'{rel} completed score must be x/{expected_n}')
        if completed and values['status'] in ('in progress', '进行中', 'not started', '尚未开始'):
            add(ERR, f'{rel} has completed data but an unfinished Status')
        if generated and taken and taken < generated:
            add(ERR, f'{rel} was taken before it was generated')
        ch = int(quiz.group(1)) if quiz else None
        if quiz:
            if ch not in chapters:
                add(ERR, f'{rel} references missing chapter {ch:02d}')
            targets = links(values['chapter'] or '', wiki=True)
            wanted = chapters[ch].relative_to(root).with_suffix('').as_posix() if ch in chapters else None
            if len(targets) != 1 or targets[0].removesuffix('.md') != wanted:
                add(ERR, f'{rel} Chapter field must match its existing chapter and filename')
            if ch in chapters and quiz.group(2) != chapters[ch].stem[3:]:
                add(ERR, f'{rel} slug disagrees with its chapter filename')
            if quiz.group(3):
                expected_link = f'notes/quiz-{ch:02d}-{quiz.group(2)}'
                if links(values['requiz_of'] or '', wiki=True) not in ([expected_link], [expected_link + '.md']):
                    add(ERR, f'{rel} needs a Re-quiz of link to the initial assessment')
        questions, kuds, correct = [], set(), 0
        for i, head in enumerate(raw_heads):
            block = text[head.end():raw_heads[i + 1].start() if i + 1 < len(raw_heads) else len(text)]
            q = {key: field(block, aliases, bold=True) for key, aliases in FIELDS.items() if key not in values}
            where = f'{rel} Q{head.group(1)}'
            for key in ('question', 'expected'):
                if not q[key]:
                    add(ERR, f'{where} is missing {FIELDS[key][0]}')
            kud = re.search(r'\(KUD:\s*(Know|Understand|Do)\s*\)', q['concepts'] or '')
            if quiz and not kud:
                add(ERR, f'{where} needs a KUD tag in Concepts tested')
            if kud:
                kuds.add(kud.group(1))
            judgment = q['judgment'] or ''
            symbol = next((x for x in ('✅', '⚠️', '❌') if judgment.startswith(x)), None)
            if completed:
                if symbol is None:
                    add(ERR, f'{where} is missing a completed judgment')
                if q['answer'] is None or q['answer'].lower() in ('', 'pending', '待定', '待作答'):
                    add(ERR, f'{where} has no submitted learner answer')
                if not q['note']:
                    add(ERR, f'{where} is missing task feedback')
                if symbol in ('⚠️', '❌') and not q['process']:
                    add(ERR, f'{where} is missing process feedback for a weak answer')
            correct += symbol == '✅'
            q['correct'] = symbol == '✅'
            questions.append(q)
        if quiz and kuds != {'Know', 'Understand', 'Do'}:
            add(ERR, f'{rel}: a quiz must include at least 1 Know, 1 Understand, 1 Do')
        if completed and score and score[0] != correct:
            add(ERR, f'{rel} Score is {score[0]}/{score[1]} but judgments give {correct}/{expected_n}')
        if completed and quiz and not re.search(r'^##\s+(?:Confidence Calibration|信心校准)\s*$', text, re.M):
            add(ERR, f'{rel} is missing its confidence calibration report (not assessed is allowed)')
        assessments[rel] = {'path': rel, 'kind': 'requiz' if quiz and quiz.group(3) else 'quiz' if quiz else 'diagnostic',
                            'chapter': ch, 'score': score[0] if score else None, 'total': score[1] if score else None,
                            'date': taken, 'completed': completed, 'conditions': values['conditions'], 'questions': questions}
        if quiz and completed and score:
            for line in index.splitlines():
                if rel not in links(line):
                    continue
                shown = re.search(r'(?:Score|分数)[:：]\s*(\d+)\s*/\s*(\d+)', line)
                if not shown or tuple(map(int, shown.groups())) != score:
                    add(ERR, f'index.md Score disagrees with {rel}')

    # Explicit event types prevent diagnostics and generation logs becoming quiz scores.
    events = []
    previous_date = None
    for match in EVENT.finditer(log):
        when = date(match.group(1), 'log.md event')
        if not when:
            continue
        if previous_date and when < previous_date:
            add(ERR, 'log.md events are not chronological')
        previous_date = when
        desc = match.group(2)
        comment = META.search(desc)
        if 'zee-tutor:' in desc and not comment:
            add(ERR, 'log.md has malformed zee-tutor event metadata')
            continue
        if comment:
            try:
                event = json.loads(comment.group(1))
            except json.JSONDecodeError:
                add(ERR, 'log.md has invalid JSON in assessment metadata')
                continue
            if not isinstance(event, dict):
                add(ERR, 'log.md assessment metadata must be an object')
                continue
            kind = event.get('event')
            if kind not in ('quiz', 'requiz', 'diagnostic', 'maintenance'):
                add(ERR, f'log.md has unknown assessment event {kind!r}')
                continue
            event = dict(event, kind=kind, date=when, structured=True)
            readable = META.sub('', desc)
            shown = re.search(r'\b(\d+)\s*/\s*(\d+)\b', readable)
            if shown and kind == 'maintenance':
                add(ERR, 'maintenance is pass/fail, not a scored chapter quiz')
            elif shown and (int(shown.group(1)) != event.get('score') or int(shown.group(2)) != (event.get('total') if kind == 'diagnostic' else 5)):
                add(ERR, 'log.md readable score disagrees with its assessment metadata')
            if kind != 'diagnostic' and (type(event.get('chapter')) is not int or event['chapter'] not in planned):
                add(ERR, 'log.md assessment event has an invalid chapter')
                continue
            if kind != 'diagnostic' and event.get('policy') != 'retrieval-v2':
                add(ERR, 'new assessment events must use policy retrieval-v2')
                continue
            if kind in ('quiz', 'requiz', 'diagnostic'):
                total = event.get('total') if kind == 'diagnostic' else 5
                if type(total) is not int or not 3 <= total <= 5 or type(event.get('score')) is not int or not 0 <= event['score'] <= total:
                    add(ERR, 'log.md assessment score is invalid')
                    continue
                if not isinstance(event.get('note'), str) or event['note'] not in assessments:
                    add(ERR, 'log.md assessment event references a missing note')
                    continue
                if kind != 'diagnostic' and any(type(event.get(key)) is not bool for key in ('independent', 'transfer')):
                    add(ERR, 'quiz events need boolean independent and transfer evidence flags')
                    continue
                if kind == 'diagnostic' and (type(event.get('start_chapter')) is not int or event['start_chapter'] not in planned):
                    add(ERR, 'diagnostic event has an invalid start_chapter')
                    continue
            elif event.get('result') not in ('pass', 'fail'):
                add(ERR, 'maintenance event must record pass or fail')
                continue
        else:
            lower = desc.lower()
            if re.search(r'diagnostic|诊断|生成|generated|initialized|初始化', lower):
                continue
            cm = re.search(r'\b(\d{1,2})-[a-z0-9]+|\bch\s*(\d{1,2})\b|第\s*(\d{1,2})\s*章', lower)
            if not cm:
                continue
            ch = int(next(x for x in cm.groups() if x))
            if re.search(r'maintenance|维护', lower):
                result = 'fail' if re.search(r'fail|未通过|不通过|失败', lower) else 'pass' if re.search(r'pass|通过', lower) else None
                event = {'kind': 'maintenance', 'chapter': ch, 'result': result}
            elif re.search(r're-?quiz|重测|再测|复测|quiz taken|quiz completed|测验完成|测验已完成', lower):
                score_match = re.search(r'\b(\d+)\s*/\s*5\b', lower)
                if not score_match or not 0 <= int(score_match.group(1)) <= 5:
                    add(ERR, 'legacy quiz event has an invalid /5 score')
                    continue
                event = {'kind': 'requiz' if re.search(r're-?quiz|重测|再测|复测', lower) else 'quiz', 'chapter': ch, 'score': int(score_match.group(1))}
            else:
                continue
            if ch not in planned:
                add(ERR, f'log.md assessment references unplanned chapter {ch:02d}')
            event.update(date=when, structured=False, policy='legacy-v1')
        events.append(event)

    # Notes and events must corroborate one another, including arithmetic and dates.
    used = set()
    for event in events:
        if event['kind'] == 'maintenance':
            continue
        candidates = [assessments[event['note']]] if event.get('note') else [a for a in assessments.values() if a['kind'] == event['kind'] and a['chapter'] == event.get('chapter') and a['date'] == event['date'] and a['score'] == event['score'] and a['completed']]
        if len(candidates) != 1:
            add(ERR, f'log.md {event["kind"]} on {event["date"]} needs one matching completed assessment note')
            continue
        assessment = candidates[0]
        rel = assessment['path']
        event['note'] = rel
        if rel in used:
            add(ERR, f'{rel} has duplicate completion events')
        used.add(rel)
        for key in ('kind', 'date', 'score'):
            if assessment[key] != event[key]:
                add(ERR, f'log.md {key} disagrees with {rel}')
        if event['kind'] != 'diagnostic' and assessment['chapter'] != event.get('chapter'):
            add(ERR, f'log.md chapter disagrees with {rel}')
        if event['kind'] == 'diagnostic' and assessment['total'] != event.get('total'):
            add(ERR, f'log.md diagnostic denominator disagrees with {rel}')
        if not assessment['completed']:
            add(ERR, f'{rel} is unfinished but has a completion event')
        if event.get('independent'):
            if assessment['conditions'] not in ('independent', '独立作答') or any(q['assistance'] not in ('none', '无') for q in assessment['questions']):
                add(ERR, f'{rel} independent flag is not supported by its conditions/assistance records')
        if event.get('transfer') and not any(q['transfer'] in ('yes', '是') and q['correct'] for q in assessment['questions']):
            add(ERR, f'{rel} transfer flag needs a correctly answered marked transfer question')
    for rel, a in assessments.items():
        # Legacy diagnostic records deliberately have no chapter-scheduling event.
        if a['completed'] and a['kind'] != 'diagnostic' and rel not in used:
            add(ERR, f'{rel} has no matching completion event in log.md')

    # Recompute the dashboard from ordered completion events. Old policy stays old.
    state = {}
    for event in events:
        ch = event.get('chapter')
        if event['kind'] == 'diagnostic' or ch not in planned:
            continue
        s = state.setdefault(ch, {'kind': None, 'when': None, 'score': None, 'consec4': 0, 'full_at': None, 'policy': None})
        when, policy = event['date'], event['policy']
        if policy != s['policy']:
            s['consec4'], s['full_at'] = 0, None
        s['policy'] = policy
        if updated and when > updated:
            add(ERR, 'progress.md Last updated precedes a completed chapter assessment')
        if event['kind'] == 'maintenance':
            if event.get('result') is None:
                add(WARN, f'Ch {ch:02d}: legacy maintenance outcome is unknown; schedule cannot be verified')
                s.update(kind=None, when=None, full_at=None, consec4=0)
                continue
            if s['kind'] != 'maint':
                add(ERR, f'Ch {ch:02d}: maintenance occurred without a preceding maintenance state')
            if event['result'] == 'pass':
                s.update(kind='maint', when=when + dt.timedelta(days=60), consec4=0)
            else:
                s.update(kind='nr', when=when + dt.timedelta(days=3 if policy == 'retrieval-v2' else 7), full_at=None, consec4=0)
            continue
        s['score'] = event['score']
        score = event['score']
        if policy == 'legacy-v1' and score == 5:
            s.update(kind='maint', when=when + dt.timedelta(days=30), consec4=0, full_at=None)
        elif score == 5:
            qualified = event.get('independent') and event.get('transfer') and event.get('note') in used
            confirmed = qualified and event['kind'] == 'requiz' and s['full_at'] is not None and (when - s['full_at']).days >= 7
            delta = 30 if confirmed else 3 if event['kind'] == 'quiz' else 7
            s.update(kind='maint' if confirmed else 'nr', when=when + dt.timedelta(days=delta), consec4=0, full_at=(s['full_at'] or when) if qualified else None)
        elif score == 4:
            s['consec4'] = s['consec4'] + 1 if event['kind'] == 'requiz' else 0
            delta = (7 if s['consec4'] == 1 else 14 if s['consec4'] == 2 else 30) if event['kind'] == 'requiz' else 3
            s.update(kind='nr', when=when + dt.timedelta(days=delta), full_at=None)
        else:
            s.update(kind='nr', when=when + dt.timedelta(days=1), consec4=0, full_at=None)
    for ch, row in rows.items():
        s = state.get(ch)
        expected_score = (s['score'], 5) if s and s['score'] is not None else None
        if row['score'] != expected_score:
            add(ERR, f'Ch {ch:02d}: progress.md Score disagrees with completed quiz history')
        if expected_score and '✅' not in row.get('quiz', '') and '🔄' not in row.get('quiz', ''):
            add(ERR, f'Ch {ch:02d}: completed quiz is not reflected in Quiz status')
        if not expected_score and '✅' in row.get('quiz', ''):
            add(ERR, f'Ch {ch:02d}: Quiz marked completed without an assessment')
        if s and s['when'] and (row[s['kind']] != s['when'] or row['maint' if s['kind'] == 'nr' else 'nr']):
            label = 'Next Review' if s['kind'] == 'nr' else 'Maintenance'
            add(ERR, f'Ch {ch:02d}: expected {label}={s["when"]} from completed assessment history')
        if not s and (row['nr'] or row['maint']):
            add(ERR, f'Ch {ch:02d}: review dates have no supporting assessment event')
    return findings


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        print(__doc__.strip())
        return 2
    findings = audit(Path(sys.argv[1]))
    for level, message in findings:
        print(f'{level}: {message}')
    errors = sum(level == ERR for level, _ in findings)
    if not findings:
        print('Record consistency checks passed; content and learning still require review.')
    print(f'\n{errors} error(s), {len(findings) - errors} notice(s)')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
