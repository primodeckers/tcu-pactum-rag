/**
 * Simula consulta lenta: fetch que nunca resolve + AbortController (mesmo padrão de api.ts).
 * Confirma que o timeout dispara e o "spinner" (flag) volta ao normal.
 */
const TIMEOUT_MS = 800
const MSG =
  'A consulta demorou demais, tente de novo ou troque de modelo'

function perguntarFake(timeoutMs = TIMEOUT_MS) {
  const ctrl = new AbortController()
  const timer = setTimeout(() => ctrl.abort(), timeoutMs)
  let carregando = true
  const inicio = Date.now()

  // Promise que só rejeita no abort — imita API/Uvicorn travado na GPU.
  const hung = new Promise((_, reject) => {
    ctrl.signal.addEventListener('abort', () => {
      const err = new DOMException('The operation was aborted.', 'AbortError')
      reject(err)
    })
  })

  return hung
    .then(() => {
      throw new Error('não deveria completar')
    })
    .catch((e) => {
      const abortou =
        (e instanceof DOMException && e.name === 'AbortError') || ctrl.signal.aborted
      if (!abortou) throw e
      return { ok: false, mensagem: MSG, elapsed: Date.now() - inicio }
    })
    .finally(() => {
      clearTimeout(timer)
      carregando = false
      // expõe flag via retorno indireto
      perguntarFake._carregando = carregando
    })
}

perguntarFake._carregando = true

const r = await perguntarFake(TIMEOUT_MS)
if (r.mensagem !== MSG) {
  console.error('FAIL mensagem:', r.mensagem)
  process.exit(1)
}
if (r.elapsed < TIMEOUT_MS - 50 || r.elapsed > TIMEOUT_MS + 1500) {
  console.error('FAIL elapsed fora do esperado:', r.elapsed)
  process.exit(1)
}
if (perguntarFake._carregando !== false) {
  console.error('FAIL spinner não resetou')
  process.exit(1)
}
console.log('OK timeout em', r.elapsed, 'ms; spinner limpo; mensagem:', r.mensagem)
