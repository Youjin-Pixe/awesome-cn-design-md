import json, pathlib
p = pathlib.Path(r'D:\WorkBuddy\spaces\2026_11_20_18-55-34\awesome-cn-design-md')
for n in ['dingtalk', 'feishu']:
    s = json.load(open(p / '_build' / 'specs' / f'{n}.json', encoding='utf-8'))
    print(n, '| dark css lines:', s['dark_implementation']['css'].count('\n') + 1)
    print('  html lines:', {c['title']: c['html'].count('\n') + 1
                            for c in s['components'] if c.get('html')})
    print('  fw lines:', {c['title']: [x['code'].count('\n') + 1 for x in c['frameworks']]
                          for c in s['components'] if c.get('frameworks')})
    print('  host blocks:', len(s['host_env']['blocks']),
          'rows:', [len(b.get('rows', [])) for b in s['host_env']['blocks']],
          '| contrast:', len(s['contrast_examples']['items']))
    md = (p / 'designs' / n / 'DESIGN.md').read_text(encoding='utf-8')
    kws = ['HTML 结构', 'React', 'Vue 3', '宿主环境规范', '正反例对比', '深色模式实现']
    print('  DESIGN.md bytes:', (p / 'designs' / n / 'DESIGN.md').stat().st_size,
          '| missing kws:', [k for k in kws if k not in md])
