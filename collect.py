import subprocess,os,json,re,html,datetime as dt,urllib.request as req,urllib.parse as url
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
BASE='https://opinion.lawmaking.go.kr'
paths=['nsmLmSts/out','ogLmPp','admpp']
names=['국회 입법','부처 입법예고','행정예고']
def get(link):
    return subprocess.check_output(['curl','-fsSL','--max-time','18','--retry','1','--proto','=https',link],stderr=subprocess.DEVNULL).decode()
def clean(s):
    return ' '.join(html.unescape(re.sub('<[^>]+>',' ',s)).split())
def extract(page,i):
    rows={}
    for href,body in re.findall(r"""<a\b[^>]*?href=["']([^"']+)["'][^>]*>(.*?)</a>""",page,re.S|re.I):
        m=re.match(r'/gcom/'+paths[i]+r'/(\d+)',href)
        if not m: continue
        title=re.search(r'class="subject"[^>]*>(.*?)</',body,re.S)
        t=clean(title[1] if title else body)
        if len(t)>3:
            rows[str(i)+'-'+m[1]]=[i,t,BASE+html.unescape(href),'']
    return rows
def listing(i):
    rows={}
    for n in range(1,4):
        try:
            page=get(BASE+'/gcom/'+paths[i]+'?pageIndex='+str(n))
            part=extract(page,i)
            if len(part)<5 or set(part)<=set(rows):break
            rows.update(part)
        except Exception:break
    return rows
def assembly(key):
    params=url.urlencode(dict(KEY=key,Type='json',ERACO='제22대',pSize=500,pIndex=1))
    data=json.loads(get('https://open.assembly.go.kr/portal/openapi/BILLRCP?'+params))
    result={}
    for row in data['BILLRCP'][1]['row']:
        if row.get('ERACO')!='제22대':continue
        link=row['LINK_URL']
        if not link or url.urlsplit(link).hostname!='likms.assembly.go.kr':continue
        result['0-'+str(row['BILL_NO'])]=[0,row['BILL_NM'],link.replace('http:','https:'),row.get('PPSL_DT') or '']
    if not result:raise ValueError()
    return result
def main():
    now=dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).isoformat(timespec='minutes')
    db=Path('history.json')
    history=json.loads(db.read_text()) if db.exists() else {}
    keys=[''.join(x.split()) for x in Path('keywords.txt').read_text().splitlines() if x.strip()]
    try:home=get(BASE+'/')
    except Exception:home=''
    status=[]
    feed=[]
    with ThreadPoolExecutor(3) as pool:
        for i,rows in enumerate(pool.map(listing,range(3))):
            mode='목록 일부' if rows else '첫 화면만'
            rows.update(extract(home,i))
            if i==0:
                if os.getenv('ASSEMBLY_KEY'):
                    try:
                        rows.update(assembly(os.environ['ASSEMBLY_KEY']))
                        mode+=' + API'
                    except Exception:mode+=' · API 실패'
                else:mode+=' · API 미연결'
            status.append([names[i],len(rows),mode if rows else '수집 실패',BASE+'/gcom/'+paths[i]])
            if not rows:print('::warning::'+names[i]+' 수집 실패')
            for uid,row in rows.items():
                hits=[k for k in keys if k in ''.join(row[1].split())]
                feed.append(row+[hits,now])
                if hits:
                    history[uid]=row+[hits,history.get(uid,[now])[-1]]
    history=dict(sorted(history.items(),key=lambda a:a[1][-1],reverse=True)[:2000])
    db.write_text(json.dumps(history,ensure_ascii=False,indent=1))
    data=dict(now=now,status=status,feed=feed,history=list(history.values()),keys=keys)
    Path('site/data.js').write_text('window.snapshot='+json.dumps(data,ensure_ascii=False))
if __name__=='__main__':main()
