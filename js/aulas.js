// Versão do .NET usada nas aulas: altere somente aqui.
const VERSAO_DOTNET = '11';
document.querySelectorAll('[data-net]').forEach(e => { e.textContent = VERSAO_DOTNET; });

document.querySelectorAll('.cod button').forEach(b => b.addEventListener('click', async () => {
  const texto = b.closest('.cod').querySelector('pre').textContent;
  try { await navigator.clipboard.writeText(texto); b.textContent = 'Copiado'; }
  catch { b.textContent = 'Selecione e copie'; }
  setTimeout(() => { b.textContent = 'Copiar'; }, 1600);
}));
document.querySelectorAll('[data-pdf]').forEach(b => b.addEventListener('click', () => print()));

const palco = document.querySelector('.palco');
if (palco) {
  const s = [...palco.querySelectorAll('.s')], pos = document.querySelector('#pos');
  let i = Math.min(Math.max((parseInt(location.hash.slice(1)) || 1) - 1, 0), s.length - 1);
  const ir = n => {
    i = Math.min(Math.max(n, 0), s.length - 1);
    s.forEach((e, k) => { e.classList.toggle('on', k === i); });
    pos.textContent = `${i + 1} / ${s.length}`;
    try { history.replaceState(null, '', '#' + (i + 1)); } catch {}
  };
  const ajustar = () => {
    const h = innerHeight - document.querySelector('.ctl').offsetHeight;
    const k = Math.min(innerWidth / 1280, h / 720);
    // O palco acompanha a proporção da janela, dentro de limites que preservam a leitura.
    const w = Math.min(innerWidth / k, 1760), a = Math.min(h / k, 1000);
    palco.style.width = w + 'px';
    palco.style.height = a + 'px';
    palco.style.transform = `scale(${k})`;
    palco.style.left = (innerWidth - w * k) / 2 + 'px';
    palco.style.top = (h - a * k) / 2 + 'px';
  };
  document.querySelector('#ant').onclick = () => ir(i - 1);
  document.querySelector('#prox').onclick = () => ir(i + 1);
  document.querySelector('#tela').onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.();
  addEventListener('keydown', e => {
    if (e.target.closest('button,a') && [' ', 'Enter'].includes(e.key)) return;
    if (['ArrowRight', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); ir(i + 1); }
    if (['ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); ir(i - 1); }
    if (e.key === 'Home') ir(0);
    if (e.key === 'End') ir(s.length - 1);
  });
  let x0 = null;
  palco.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  palco.addEventListener('touchend', e => { const d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 50) ir(i + (d < 0 ? 1 : -1)); });
  addEventListener('resize', ajustar); addEventListener('hashchange', () => ir((parseInt(location.hash.slice(1)) || 1) - 1));
  ajustar(); ir(i);
}
