"""v121: firewall-ready and demo polish.
- A Content-Security-Policy that lets the page talk only to the server it is hosted on: no third-party scripts, styles,
  fonts, images, frames or connections, so it runs unchanged behind Emory's firewall and proves it in the browser.
- The optional meaning-search model is only tried when it can load; otherwise keyword search runs silently instead of
  showing a status line about a launcher file that does not exist."""
import sys
path = sys.argv[1]
s = open(path, encoding='utf-8').read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:90])
    s = s.replace(old, new)

CSP = ("default-src 'self'; script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval' blob:; style-src 'self' 'unsafe-inline'; "
       "img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self' blob: data:; worker-src 'self' blob:; "
       "media-src 'self' data: blob:; object-src 'none'; base-uri 'self'; form-action 'self'")
rep('<meta name="viewport" content="width=device-width,initial-scale=1">\n',
    '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    '<!-- Firewall-ready: the page may only reach the server it is hosted on. Every script, style, font and image is\n'
    '     inside this file; nothing is fetched from a third party, and no cookies are set. -->\n'
    '<meta http-equiv="Content-Security-Policy" content="' + CSP + '">\n'
    '<meta name="referrer" content="strict-origin-when-cross-origin">\n')

rep("""    status.textContent = location.protocol === 'file:' ? 'Meaning search needs the page opened through Open_Atlas.bat or the hosted link (browsers block it from a saved file) - keyword results' : 'Meaning search unavailable - keyword results'""",
    """    status.textContent = ''""")
rep("""  }catch(e){
    v95SemanticFailure()
    return
  }""", """  }catch(e){
    // v121: the model files are optional; without them keyword and related-term matching stands on its own
    V95.semDead = true
    v95SemanticFailure()
    return
  }""")
rep("""async function v95SemanticRerank(state){
  if(!v95SemanticAllowed(state.q)){""", """async function v95SemanticRerank(state){
  if(location.protocol === 'file:' || V95.semDead || !v95SemanticAllowed(state.q)){""")
open(path, 'w', encoding='utf-8').write(s)
print('ok')

# phone graph list: a person centered from anywhere (a profile's "Center in graph", a search, Saved) now fills the list
s = open(path, encoding='utf-8').read()
rep("""  const st = [...(typeof STARRED!=='undefined' ? STARRED : [])];
  if(st.length) show(st[0]);
})();""", """  const st = [...(typeof STARRED!=='undefined' ? STARRED : [])];
  if(st.length) show(st[0]);
  // v121: on a phone, centering someone (a profile's "Center in graph", Saved, a search) used to leave this list empty
  if(typeof focusPI === 'function'){
    const v121BaseFocus = focusPI;
    focusPI = function(id){ const r = v121BaseFocus.apply(this, arguments); try{ if(PIS[id]) show(id); }catch(e){} return r; };
  }
})();""")
open(path, 'w', encoding='utf-8').write(s)
print('ok2')

# the optional sign-in server is probed only when the host says it runs one, so a plain static host logs no 404
s = open(path, encoding='utf-8').read()
rep("""<meta name="referrer" content="strict-origin-when-cross-origin">\n""",
    """<meta name="referrer" content="strict-origin-when-cross-origin">\n"""
    """<!-- Set to "on" only when the optional Lab Atlas sign-in server (/api, /auth) is deployed beside this file. -->\n"""
    """<meta name="atlas-server" content="off">\n""")
rep("""try{if(!/^https?:$/.test(location.protocol))throw new Error('opened as a file');const r=await fetch('/api/me'""",
    """try{if(!/^https?:$/.test(location.protocol))throw new Error('opened as a file');if(((document.querySelector('meta[name="atlas-server"]')||{}).content||'off')!=='on')throw new Error('no sign-in server');const r=await fetch('/api/me'""")
open(path, 'w', encoding='utf-8').write(s)
print('ok3')

# results land below the sticky search bar instead of under it (the count and the first result were hidden)
s = open(path, encoding='utf-8').read()
rep("$('#fOut').scrollIntoView({behavior:REDUCE?'auto':'smooth', block:'nearest'})", "v121ShowResults(false)")
rep("$('#fOut').scrollIntoView({behavior:REDUCE?'auto':'smooth', block:'start'})", "v121ShowResults(true)")
rep("""async function v95SemanticRerank(state){""", """function v121ShowResults(always){
  const out = document.getElementById('fOut'), m = (typeof MAIN !== 'undefined' && MAIN) || document.querySelector('main');
  if(!out || !m) return;
  const f = document.querySelector('#v-find .finder');
  const stick = f && getComputedStyle(f).position === 'sticky' ? f.getBoundingClientRect().height : 0;
  const mTop = m.getBoundingClientRect().top, oTop = out.getBoundingClientRect().top - mTop;
  const hidden = oTop < stick + 4, far = oTop > m.clientHeight * 0.55;
  if(!always && !hidden && !far) return;
  m.scrollTo({top: Math.max(0, m.scrollTop + oTop - stick - 12), behavior: REDUCE ? 'auto' : 'smooth'});
}
async function v95SemanticRerank(state){""")
open(path, 'w', encoding='utf-8').write(s)
print('ok4')
