# Curadoria do Golden (piloto)

## Arquivos

| Arquivo | Papel |
|---|---|
| `candidatos_v0.jsonl` | 153 candidatos gerados por LLM (não publicados como Golden) |
| `piloto_juiz_opus.jsonl` | Pré-filtro automático (Claude Opus API), amostra de 20 |
| `piloto_revisao_humana.jsonl` | Decisões manter/editar/rejeitar (rascunho assistido) |
| `golden_piloto_v0.jsonl` | **Golden piloto** — só itens aceitos após curadoria assinada |
| `piloto_rejeitados.jsonl` | Itens rejeitados (auditoria) |

## Como publicar

```powershell
# PowerShell: sem aspas (recomendado) ou aspas simples
.venv\Scripts\python.exe scripts\publicar_piloto_golden.py --revisor Alexandre Ferreira Ponte
.venv\Scripts\python.exe scripts\publicar_piloto_golden.py --revisor 'Alexandre Ferreira Ponte'

# Ou sem --revisor: o script pergunta o nome
.venv\Scripts\python.exe scripts\publicar_piloto_golden.py
```

O nome em `--revisor` é quem **assume** a curadoria (vai em `revisado_por`).
As observações registram assistência de Opus + Claude Code; a responsabilidade é humana.

## Próximo

Escalar o mesmo fluxo aos ~100 pares; publicar no Hugging Face com este README de método.
