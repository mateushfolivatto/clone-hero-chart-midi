---
name: clone-hero-drum-library
description: Buscar, validar, deduplicar e instalar charts de bateria para Clone Hero (Encore e RhythmVerse), cruzar playlists públicas do Spotify ou Qobuz com o catálogo instalado e atualizar o índice pesquisável no GitHub usando apenas módulos locais auditados. Use quando o usuário pedir para adicionar músicas/playlists ao Clone Hero, verificar se uma faixa já existe ou limpar duplicatas em Songs.
---

# Biblioteca de charts de bateria para Clone Hero

Este runbook usa exclusivamente os módulos locais auditados em
`src/drumforge/library/`, sem instalar skills, gerenciadores ou binários não
oficiais de terceiros.

## Regras de segurança e limites

- **Somente código local auditado:** use `drumforge.library.*` e o conversor
  Onyx 20261016 já pinado por SHA256 em `onyx_recovery.py`. Nunca baixe
  skills, extensões ou executáveis de terceiros sem auditoria e aprovação.
- **Receitas e helpers pinados são imutáveis:** nunca altere arquivos listados
  em `src/drumforge/library/collection_index.json` ou `recover_pilot.py`
  (`pilot_01.json`, `collection_02..52.json`, `onyx_recovery.py`,
  `sevenzip.py`, `mega_recovery.py`, `local_library.py`, etc.).
- **Privacidade e higiene no Git:** nunca versione áudios, charts,
  `badsongs.txt`, caches temporários (`song-library/data/`) ou caminhos
  pessoais do computador. Use `<PASTA_SONGS>` em documentos e skills.
- **Fidelidade de bateria:** rejeite sempre charts de 5 pistas
  (`five_lane_drums=True`, MIDI 101 ou `.chart` nota 5), nunca invente bumbos,
  nunca substitua o áudio pareado original e priorize **Pro Drums / Expert** e
  **dois pedais (Expert+ / 2x Kick)**.

## 1. Conferir se a música já existe

Antes de pesquisar downloads, consulte o catálogo instalado e as receitas:

```text
uv --cache-dir .uv-cache run --locked python -m drumforge.library.catalog check --artist "<ARTISTA>" --title "<TITULO>"
```

- Para **playlists públicas do Spotify** (`open.spotify.com/playlist/<ID>`):
  consulte `https://open.spotify.com/embed/playlist/<ID>` e leia
  `props.pageProps.state.data.entity.trackList` no JSON de `__NEXT_DATA__`.
  Quando o ID começar com `37i9dQZF1`, avise que é um **Mix gerado pelo
  Spotify** (sem login retorna a versão pública padrão, que pode diferir do
  app do usuário).
- Para **playlists públicas do Qobuz**: use `python -m drumforge.library.qobuz`.
- Para descobrir `<PASTA_SONGS>` localmente sem expô-la no Git, verifique
  `settings.ini` do Clone Hero ou confirme o caminho com o usuário.

## 2. Pesquisar fontes públicas (Pro Drums + dois pedais primeiro)

1. **Encore (`https://api.enchor.us/search`):**
   - Faça `POST` JSON com `{"search": "<consulta>", "page": 1, "per_page": 25}`.
   - Filtre charts de 4 pistas com bateria (`five_lane_drums == False` e
     `"drums"` em `notesData.instruments` ou `diff_drums >= 0`).
   - Ordene priorizando `notesData.has2xKick == True`, `pro_drums == True` e
     charters confiáveis (ex.: Harmonix).
   - O download nativo em SNG fica em `https://files.enchor.us/<md5>.sng`.
   - Use também `/search/advanced` por artista quando a busca simples falhar.

2. **RhythmVerse (`drumforge.library.rhythmverse.search`):**
   - Busque sempre por **artista** (`search(artist, "all", cache_dir)`), nunca
     por `"artista titulo"`, porque a API costuma omitir resultados na busca
     combinada.
   - Priorize pistas de `2x`/`double` no nome do arquivo e pacotes CH/PS ou
     RB3CON; envie `Referer: https://rhythmverse.co/songfile/<file_id>` ao
     baixar.

3. **Evidência real acima do catálogo:**
   - Flags `pro_drums=False` na API ou no `song.ini` podem esconder marcadores
     reais de tons/pratos. Sempre inspecione as notas após extrair antes de
     descartar uma fonte.
   - Um total `0` de notas opcionais (MIDI 95 / `.chart` 32) não prova redução
     para um pedal, pois algumas edições gravam todos os bumbos como notas
     comuns; reporte como não confirmado se não houver declaração do autor.

## 3. Baixar, validar e instalar direto em `<PASTA_SONGS>/Pedidos/`

1. Gere um manifesto JSON temporário em `song-library/data/pedidos/<lote>.json`
   (pasta ignorada pelo Git) com candidatos em ordem de prioridade:

   ```json
   [
     {
       "label": "Artista - Música",
       "candidates": [
         {"id": "enc_xxxxxxxx", "url": "https://files.enchor.us/<md5>.sng"},
         {"id": "rv_xxxxxxxx", "url": "https://rhythmverse.co/...", "referer": "https://rhythmverse.co/songfile/<file_id>"}
       ]
     }
   ]
   ```

2. Execute o instalador auditado:

   ```text
   uv --cache-dir .uv-cache run --locked python -m drumforge.library.direct_install --batch-json song-library/data/pedidos/<lote>.json --dest "<PASTA_SONGS>/Pedidos" --work-dir song-library/data/pedidos --catalog-csv song-library/catalogo-instalado.csv --report-out song-library/data/pedidos/<lote>-report.json
   ```

O instalador:
- aceita **SNG v1**, **ZIP** e **RB3CON** (convertido via Onyx 20261016 sem
  flags `+RTS` no Windows, com logs e `.tempos.jsonl` em `data/pedidos/logs/`);
- extrai apenas arquivos de runtime (`song.ini`, chart, áudio e imagens);
- rejeita charts de 5 pistas, áudio ausente/vazio e ZIP corrompido;
- aplica `pro_drums = True` no `song.ini` somente quando há marcadores reais
  no chart;
- bloqueia duplicatas comparando `chart_sha256` contra
  `song-library/catalogo-instalado.csv` e o próprio lote;
- recusa sobrescrever pastas já existentes.

## 4. Auditar e limpar duplicatas em `<PASTA_SONGS>`

Quando o usuário pedir limpeza de repetidas:

1. Escaneie com `drumforge.library.local_library.scan(root, "Songs")`.
2. Separe:
   - **Duplicatas exatas / mesmo `chart_sha256`**: verifique conteúdo completo
     das pastas e igualdade de hash SHA256 (e de áudio quando aplicável) antes
     de remover. Se houver pasta parcial no topo sobrepondo uma cópia completa
     aninhada, remova a parcial e depois achate a completa.
   - **Mesmo artista/título com charts diferentes**: preserve ambos e liste
     para escolha explícita do usuário.
3. Ao achatar pastas aninhadas (ex.: `Songs/Songs/` ou `Novas-musicas/`),
   valide ausência de colisões antes de mover e só apague o wrapper quando
   estiver vazio.

## 5. Atualizar catálogo no GitHub e validar entrega

1. Ressincronize o catálogo versionado:

   ```text
   uv --cache-dir .uv-cache run --locked python -m drumforge.library.catalog sync --songs-dir "<PASTA_SONGS>" --csv song-library/catalogo-instalado.csv --md song-library/MUSICAS.md
   ```

2. Confirme no JSON retornado:
   - `duplicatas_chart == 0` e `avisos_scan == 0`;
   - total de músicas compatível com o esperado;
   - apenas caminhos relativos dentro de `Songs/` no CSV e no Markdown.
3. Verifique os gates configurados antes de fechar no Git (branch dedicada →
   commit → `merge --no-ff` em `main` → `push origin main`):
   - `uv --cache-dir .uv-cache lock --check`
   - `uv --cache-dir .uv-cache run --locked ruff check src tests`
   - `uv --cache-dir .uv-cache run --locked ruff format --check src tests`
   - `uv --cache-dir .uv-cache run --locked mypy`
   - `uv --cache-dir .uv-cache run --locked pytest -k "not mega_recovery" -q`
   - `git diff --check` e conferência de ausência de caminhos pessoais.
   *(Nota: no Windows com CPython 3.12 gerenciado pelo `uv`, `test_mega_recovery.py`
   pode falhar por `libcrypto-3-x64.dll` vs `libcrypto-3.dll`; não altere
   `mega_recovery.py` pinado — reporte o fato com honestidade.)*
4. Na resposta final ao usuário:
   - mostre tabela das músicas instaladas (origem, bumbos base e 2x opcionais);
   - liste explicitamente músicas indisponíveis ou de 5 pistas rejeitadas;
   - lembre de ativar **Modifiers → 2x Kick** para notas opcionais Expert+;
   - peça ao usuário rodar **Scan Songs** no Clone Hero (nunca declare
     compatibilidade no jogo sem confirmação real).
