# Undefeatable (Sonic Frontiers) — lote 54

O lote **54** contém a edição selecionada de **Undefeatable** (*Sonic Frontiers OST* — SEGA SOUND TEAM / Tomoya Ohtani / Kellin Quinn) em **Pro Drums / Expert**:

| Música | Artista | Chart | Origem | Bumbos (base + extras) | Dois pedais |
| --- | --- | --- | --- | ---: | --- |
| [Undefeatable](https://drive.google.com/drive/folders/1FA4heZkJGKhAiKLeIwYRSylsc9N27d9L) | Tomoya Ohtani | Hoph2o/Benimaru | Drive (`files`, Encore `346877`) | 827 + 275 (**1.102**) | Confirmado (MIDI `95`) |

## Comparação das seis edições nativas inspecionadas

Todas as seis edições nativas disponíveis foram baixadas e inspecionadas localmente; todas são **4 pistas Pro Drums / Expert** e nenhuma estava presente na biblioteca instalada (`catalogo-instalado.csv`) ou nos lotes 01–53:

| Charter | Formato | Notas Expert | Bumbos (base + extras) | Marcadores | Dificuldades | Áudio | Status |
| --- | --- | ---: | ---: | ---: | --- | --- | --- |
| **Hoph2o/Benimaru** (`encore_346877`) | Drive (`files`) | 2.276 | 827 + 275 (**1.102**) | 151 tons (`110/112`) | EMHX (4.400 inf.) | `song.ogg` + `crowd.ogg` | **Selecionada (lote 54)** |
| Equinox (`bd739dc2...`) | RV (`zip`) | 2.403 | 894 + 200 (1.094) | 154 tons (`110/111/112`) | Só Expert | `song.ogg` | Reserva validada |
| Underoath628 v2_ps (`63b61a55...`) | RV (`zip`) | 2.253 | 936 + 0 (936) | 146 tons (`110/111/112`) | EMHX (4.080 inf.) | 5 stems (`drums`, `guitar`, `rhythm`, `vocals`, `song`) | Reserva validada (2x não confirmado) |
| TheNathannator (`308c9a97...`) | Drive (`7z`) | 2.198 | 816 + 277 (1.093) | 718 pratos | Só Expert | `song.ogg` | Reserva validada |
| SunnieD_ (`1077ce21...`) | Drive (`files`) | 2.135 | 821 + 266 (1.087) | 149 tons (`110/111/112`) | Só Expert | `song.opus` | Reserva validada |
| NotMawii (`encore_421775`) | Drive (`files`) | 1.852 | 528 + 524 (1.052) | 643 pratos | Só Expert | `song.ogg` | Reserva validada |

Três pacotes de console Rock Band 3 (RB3CON) também apareceram na pesquisa (`ThreeAreEss` 2x `63c5e3f5c53cd2.51800218`, `ThreeAreEss` 1x `63c5e3773930a2.69471749` e `Underoath628` `63b6159ebfa185.47616195`), além da referência ParaDB `M4C0AF7`, mas **não foram baixados nem convertidos** porque seis fontes nativas Pro Drums já estavam disponíveis sem Onyx.

## Observações importantes

- **Por que `Hoph2o/Benimaru` venceu:** tem o **maior total de bumbos com 2x** (1.102), `pro_drums = True` já gravado nativamente pelo autor (sem necessidade de patch no `song.ini`), todas as quatro dificuldades (**EMHX** — 4.400 notas inferiores), nome de artista correto (`Tomoya Ohtani`) e áudio com volume saudável (`song.ogg` médio -10,4 dB, pico 0,0 dB).
- **Por que as principais reservas não venceram:**
  - **Equinox:** tem mais notas Expert básicas (2.403) e usa as três pistas de tom (154 marcadores), mas traz 8 bumbos a menos no total com 2x (1.094 vs 1.102), apenas dificuldade Expert e erro de digitação no `song.ini` (`Tomaya Ohtani`).
  - **Underoath628 v2_ps:** destaca-se pelos **5 stems de áudio** (incluindo `drums.ogg` separado e `song.ogg` apenas como fundo a -46,3 dB), mas possui **936 bumbos e zero extras MIDI 95** (116–166 a menos que as cinco edições 2x confirmadas), mantendo `double_kick = unverified`.
- **Link desatualizado no RhythmVerse:** a entrada `7080670dd4e14d1da8c2779cba6de629` para `Hoph2o/Benimaru` aponta para uma pasta do Drive com **HTTP 404**; o lote 54 usa a pasta ativa informada pelo **Encore** (`chartId 346877`).
- **Dois pedais (`Modifiers → 2x Kick`):** há **275 notas opcionais de bumbo duplo (MIDI `95`)**. No Clone Hero, ative **Modifiers → 2x Kick** para jogar os 1.102 bumbos completos. Nenhum bumbo foi inventado e notas/áudio originais permanecem intactos.

## Baixar pelo PowerShell (somente o lote 54)

Requer Python 3.11 ou mais recente e Windows 10/11 x64; reserve **1 GB livre** (o pacote tem ~9,7 MB). Não exige `uv`, FFmpeg, Mido, Onyx, 7-Zip ou login.

Espere outro baixador terminar ou encerre-o com Ctrl+C antes de executar:

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $base = 'https://raw.githubusercontent.com/mateushfolivatto/clone-hero-chart-midi/main/src/drumforge/library'
    $pasta = Join-Path $env:USERPROFILE 'Downloads\CH-Pedidos'
    $baixador = Join-Path $pasta 'Baixador'
    New-Item -ItemType Directory -Path $baixador -Force | Out-Null
    foreach ($arquivo in @('recover_pilot.py', 'onyx_recovery.py', 'sevenzip.py', 'mega_recovery.py', 'collection_index.json')) {
        Invoke-WebRequest -Uri "$base/$arquivo" -OutFile (Join-Path $baixador $arquivo) -UseBasicParsing
    }
    $indice = Get-Content -LiteralPath (Join-Path $baixador 'collection_index.json') -Raw | ConvertFrom-Json
    $lote = $indice.batches | Where-Object { $_.number -eq 54 }
    if (-not $lote -or $lote.manifest -ne 'collection_54.json') { throw 'Lote 54 nao encontrado. Atualize e tente novamente.' }
    Invoke-WebRequest -Uri "$base/$($lote.manifest)" -OutFile (Join-Path $baixador $lote.manifest) -UseBasicParsing
    py -3 (Join-Path $baixador 'recover_pilot.py') --restante --lote 54 --destino $pasta
    if ($LASTEXITCODE -ne 0) { throw 'Ha pendencias ou a execucao foi interrompida. Execute novamente para retomar.' }
    Invoke-Item (Join-Path $pasta 'Songs')
}
```

Copie a pasta **MixDrumRock - Lote 54 - Undefeatable** de dentro de `Songs` para a biblioteca configurada no Clone Hero (ou extraia o `MixDrumRock-lote-54.zip` criado em `Downloads\CH-Pedidos` — instale apenas uma cópia) e execute **Scan Songs**. Selecione **Pro Drums / Expert** e ative **Modifiers → 2x Kick** se quiser as 275 notas extras. Mantenha o ZIP, `Downloads` e backups fora das pastas escaneadas.

O mesmo comando retoma downloads e preserva arquivos editados localmente. No jogo, procure pelo artista **Tomoya Ohtani** ou pelo título **Undefeatable**.

## Verificação e coleção

Foram conferidos **5 arquivos** (`9.722.319` bytes), **2 áudios completos** (`song.ogg` e `crowd.ogg`, 267,7 s), **2.276 notas Expert básicas**, **827 bumbos básicos** e **275 bumbos opcionais** (`1.102` com 2x). A recuperação isolada em Python padrão (`python3 -I -S`) baixou novamente os originais do Drive, gerou `MixDrumRock-lote-54.zip` (`9.628.348` bytes) e passou pela retomada offline sem rede preservando todos os **11 arquivos** (hashes, tamanhos e datas).

A coleção padrão agora tem **789 charts** (672 Pro Drums e 117 Drums comuns), mais a alternativa opcional de *Nightmare*. Receitas anteriores, correções do Onyx, cobertura histórica do Qobuz e estudos congelados foram preservados.

Fontes, reservas e pacotes apenas pesquisados estão no [relatório](reports/undefeatable.csv); detalhes técnicos em [library-undefeatable-verification.md](../docs/library-undefeatable-verification.md). Execução nativa no Windows, Scan Songs, sincronismo percebido, teste nos pedais e atualização de `catalogo-instalado.csv` após instalar ainda dependem do seu PC/jogo.

## Próxima sessão

```text
No projeto clone-hero-chart-midi, leia AGENTS.md, CODEX_KICKOFF.md, CONTEXT.md,
BACKLOG.md, lessons.md e .agents/skills/drum-audio-diagnostics/SKILL.md.
Leia song-library/UNDEFEATABLE.md e song-library/CONTINUACAO.md.
O lote 54 adiciona Undefeatable (Tomoya Ohtani / Sonic Frontiers OST, charter
Hoph2o/Benimaru, Pro Drums / Expert, 2.276 notas, 827 + 275 bumbos MIDI 95 =
1.102 com 2x, dificuldades EMHX). Cinco outras edições nativas ficam como
reservas validadas em song-library/reports/undefeatable.csv (destaque para
Equinox e Underoath628 v2_ps com 5 stems mas 2x não confirmado). Preserve áudio
e notas originais, receitas antigas, Nightmare opcional, correções do Onyx e
estudos congelados. A coleção padrão soma 789 charts. Consulte BACKLOG.md
DCF-LIB-026. Após o usuário instalar o lote 54 e testar no Clone Hero, atualize
song-library/catalogo-instalado.csv e registre o resultado de Scan Songs/playtest.
```
