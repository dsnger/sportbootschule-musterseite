p='rahmen.py'; s=open(p).read()
s=s.replace('class="btn btn-secondary btn-small header-cta"','class="btn btn-primary btn-small header-cta"'); open(p,'w').write(s)
p='assets/css/stil.css'; s=open(p).read()
s=s.replace('.nav-list a[aria-current="page"], .nav-list a.is-active { background: var(--surface-2); color: var(--navy); }',
 '.nav-list > li > a[aria-current="page"], .nav-list > li > a.is-active { color: var(--navy); text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 8px; }')
s=s.replace('.nav-toggle.is-active { background: var(--surface-2); color: var(--navy); }',
 '.nav-toggle.is-active { color: var(--navy); text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 8px; }')
s=s.replace('.status--wenig::before { background: var(--warn); }','.status--wenig { color: var(--accent); font-weight: 600; }\n.status--wenig::before { background: var(--accent); }')
open(p,'w').write(s)
