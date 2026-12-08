#!/usr/bin/env python3
"""Assemble truepokerdealer.com (Ivorey) page snippets from parts/.
Each page = parts/<page>.main.html wrapped in the shared css, header, footer.
Output: <page>.html (paste into the page's Custom Code element via copy.html?f=<page>).
Pages still in draft get a noindex line; remove DRAFT entries when they go live."""
import os
D=os.path.dirname(os.path.abspath(__file__))
P=lambda n:open(os.path.join(D,'parts',n)).read()
DRAFT={'legal-shell','home','complete-course','pathway-call','freelessons','remote-dealer-school','manage','contact'}
for fn in sorted(os.listdir(os.path.join(D,'parts'))):
    if not fn.endswith('.main.html'): continue
    page=fn[:-10]
    out=(('<meta name="robots" content="noindex"><!-- REMOVE the noindex line when this replaces the live page -->' if page in DRAFT else '')
         +P('css.html')+'<div class="tpd-new">'+P('header.html')+P(fn)+P('sticky.html')+P('footer.html')+'</div>'+P('tail.html'))
    open(os.path.join(D,page+'.html'),'w').write(out); print(page,len(out))
