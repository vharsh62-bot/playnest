import json
DB={};REG=set();OFF={'v':False}
async def handler(route,req):
    if OFF['v']: return await route.abort()
    fn=req.url.split('/rpc/')[-1].split('?')[0];a=json.loads(req.post_data or '{}')
    H={'access-control-allow-origin':'*','content-type':'application/json'}
    if fn=='get_state':
        return await route.fulfill(status=200,headers=H,body=json.dumps(DB.get(a.get('p_code'),{'state':{},'version':0})))
    if fn=='put_state':
        cur=DB.get(a['p_code'],{'state':{},'version':0})
        if (a.get('p_expected') or 0)!=cur['version']: return await route.fulfill(status=200,headers=H,body=json.dumps({'ok':False}))
        DB[a['p_code']]={'state':a['p_state'],'version':cur['version']+1}
        return await route.fulfill(status=200,headers=H,body=json.dumps({'ok':True,'version':cur['version']+1}))
    if fn=='register_family':
        if a['p_famkey'] in REG: return await route.fulfill(status=200,headers=H,body=json.dumps({'ok':False,'error':'family'}))
        REG.add(a['p_famkey']);return await route.fulfill(status=200,headers=H,body=json.dumps({'ok':True}))
    return await route.fulfill(status=200,headers=H,body=json.dumps({'ok':True}))
