/* Temporary maintenance mode (Vercel Routing Middleware).
   Every request gets the maintenance page until MAINTENANCE_UNTIL, then the site serves normally
   with no redeploy needed. Delete this file and package.json afterwards if you no longer need them. */
import { next } from '@vercel/functions';

const MAINTENANCE_UNTIL = '2026-12-14T15:45:00+05:30';
const UNTIL_MS = Date.parse(MAINTENANCE_UNTIL);

export const config = { matcher: ['/(.*)'] };

const PAGE = `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Maintenance | KIOT Training Visualizers</title>
<style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;padding:24px;background:#0b1210;color:#ecf4ee;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
@media (prefers-color-scheme:light){body{background:#f4f8f5;color:#10201a}.card{background:#fff!important;border-color:#d3e2d8!important}p,.left{color:#3d5247!important}}
.card{max-width:520px;width:100%;text-align:center;background:#121c18;border:1px solid #25362e;border-radius:18px;padding:40px 28px}
.logo{display:inline-grid;place-items:center;width:56px;height:56px;border-radius:14px;background:linear-gradient(135deg,#10b981,#34d399 45%,#a3e635);color:#06251a;font:800 20px ui-monospace,Consolas,monospace}
h1{margin:20px 0 8px;font-size:1.6rem}p{margin:0 0 6px;color:#b3c4ba;line-height:1.6}
.when{display:inline-block;margin-top:18px;padding:8px 16px;border-radius:999px;border:1px solid #34d399;color:#34d399;font:700 .9rem ui-monospace,Consolas,monospace}
.left{margin-top:14px;font:600 .85rem ui-monospace,Consolas,monospace;color:#b3c4ba}
</style></head><body><main class="card">
<div class="logo" aria-hidden="true">{ }</div>
<h1>We are doing some maintenance</h1>
<p>The KIOT Training Visualizers are being updated.</p><p>Please check back shortly.</p>
<div class="when">Back at 3:45 PM IST</div>
<div class="left" id="left" aria-live="polite"></div>
</main>
<script>
var until=${UNTIL_MS};
function tick(){var s=Math.max(0,Math.round((until-Date.now())/1000));
 if(s===0){location.reload();return;}
 var m=Math.floor(s/60),r=s%60;document.getElementById("left").textContent="About "+(m>0?m+" min "+(r<10?"0":"")+r+" s":r+" s")+" to go";}
tick();setInterval(tick,1000);
</script></body></html>`;

export default function middleware(request) {
  const now = Date.now();
  if (now >= UNTIL_MS) return next();

  const url = new URL(request.url);
  /* owner preview: open /__preview once to browse the real site for an hour while maintenance is on */
  if (url.pathname === '/__preview') {
    return new Response(null, { status: 302, headers: { Location: '/', 'Set-Cookie': 'kiot_preview=1; Path=/; Max-Age=3600; SameSite=Lax; Secure', 'Cache-Control': 'no-store' } });
  }
  if ((request.headers.get('cookie') || '').includes('kiot_preview=1')) return next();

  return new Response(PAGE, {
    status: 503,
    headers: {
      'Content-Type': 'text/html; charset=utf-8',
      'Retry-After': String(Math.max(1, Math.ceil((UNTIL_MS - now) / 1000))),
      'Cache-Control': 'no-store',
      'X-Robots-Tag': 'noindex',
    },
  });
}
