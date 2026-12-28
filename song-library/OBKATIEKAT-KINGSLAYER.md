# OBKATIEKAT e Kingslayer — lote 53

O lote **53** contém cinco músicas novas em **Pro Drums / Expert**:

| Música | Artista | Chart | Origem | Bumbos (base + extras) | Dois pedais |
| --- | --- | --- | --- | ---: | --- |
| [BREAK](https://drive.google.com/drive/folders/1eem0cV8TOCu6o5PhpcdDKDAVM-zUxx0P) | Obkatiekat | Speeder | Drive (`files`) | 644 + 108 (752) | Confirmado (`.chart 32`) |
| [To the Hellfire (Lorna Shore cover)](https://rhythmverse.co/songfile/4421c2bbc0344051bd21a674771699a3) | OBKATIEKAT | Deltarak & NCV | Drive (`7z`) | 1.483 + 1.322 (2.805) | Confirmado (`.chart 32`) |
| [A Match Into Water (Cover)](https://drive.google.com/drive/folders/1zFoAzzauti6LzTxvkMTkpQT1gqqZq7Bn) | CottontailVA, Obkatiekat | Speeder | Drive (`files`) | 593 + 0 | Não confirmado |
| [Chu Chu Lovely](https://drive.google.com/drive/folders/1tm66r_B35o4xvlMBShryiMtiDNJcEcbi) | Bao Feat Obkatiekat | Sang Duta & FbS-13 | Drive (`files`) | 520 + 0 | Não confirmado |
| [Kingslayer](https://rhythmverse.co/songfile/77bd919418894f12ab8a7104ea82181d) | Bring Me The Horizon ft. Babymetal | Mrluigibear (Gunnard Magnuson) | Drive (`zip`) | 507 + 57 (564) | Confirmado (MIDI `95`) |

## Observações importantes

- **Cover de *Kingslayer* da OBKATIEKAT:** não existe chart pública de bateria nos catálogos consultados (no Chorus Encore há apenas chart de guitarra, sem bateria). Por isso este lote traz a versão **original** de Bring Me The Horizon (ft. BABYMETAL) e as quatro faixas com bateria encontradas da OBKATIEKAT.
- **Dois pedais (`Modifiers → 2x Kick`):** três músicas têm notas opcionais de bumbo duplo confirmadas no arquivo — *BREAK* (108), *To the Hellfire* (1.322) e *Kingslayer* (57). No Clone Hero, ative **Modifiers → 2x Kick** para jogar essas notas extras. Em *A Match Into Water (Cover)* e *Chu Chu Lovely* há zero extras e nenhuma declaração verificável de 2x completo; nenhum bumbo foi inventado.
- **Por que *Kingslayer* de Mrluigibear foi escolhida:** as duas edições encontradas de Bring Me The Horizon foram baixadas e inspecionadas. A escolhida (ZIP, 4 stems de áudio não silenciosos: `drums.ogg`, `guitar.ogg`, `bass.ogg`, `vocals.ogg`, 22 marcadores de tom, dificuldades inferiores e 507 + 57 bumbos) ficou à frente da reserva `SunnieD_` (1 `song.opus`, 5 marcadores de tom, só Expert e 479 + 59 bumbos).
- **Pro Drums configurado automaticamente:** os catálogos exibiam `pro_drums=false`/`0`, mas todos os cinco arquivos reais já continham marcadores de prato ou tom. O único ajuste feito é `pro_drums = True` no `song.ini`; áudio e notas originais permanecem intactos.

## Baixar pelo PowerShell (somente o lote 53)

Requer Python 3.11 ou mais recente e Windows 10/11 x64; reserve **1 GB livre**. O leitor portátil de 7-Zip (versão e SHA256 fixos) é baixado automaticamente para extrair o `.7z` de *To the Hellfire*, sem executar instalador nem pedir administrador. Não exige `uv`, FFmpeg, Mido ou login.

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
    $lote = $indice.batches | Where-Object { $_.number -eq 53 }
    if (-not $lote -or $lote.manifest -ne 'collection_53.json') { throw 'Lote 53 nao encontrado. Atualize e tente novamente.' }
    Invoke-WebRequest -Uri "$base/$($lote.manifest)" -OutFile (Join-Path $baixador $lote.manifest) -UseBasicParsing
    py -3 (Join-Path $baixador 'recover_pilot.py') --restante --lote 53 --destino $pasta
    if ($LASTEXITCODE -ne 0) { throw 'Ha pendencias ou a execucao foi interrompida. Execute novamente para retomar.' }
    Invoke-Item (Join-Path $pasta 'Songs')
}
```

Copie a pasta **MixDrumRock - Lote 53 - OBKATIEKAT e Kingslayer** de dentro de `Songs` para a biblioteca configurada no Clone Hero (ou extraia o `MixDrumRock-lote-53.zip` criado em `Downloads\CH-Pedidos` — instale apenas uma cópia) e execute **Scan Songs**. Selecione **Pro Drums / Expert**. Mantenha o ZIP, `Downloads` e backups fora das pastas escaneadas.

O mesmo comando retoma downloads e preserva arquivos editados localmente.

## Verificação e coleção

Foram conferidos **25 arquivos**, **8 áudios completos** (4 stems em *Kingslayer* + 1 arquivo por faixa nas quatro da OBKATIEKAT), **9.428 notas Expert básicas**, **3.747 bumbos básicos** e **1.487 bumbos opcionais** (5.234 com 2x). A recuperação isolada em Python padrão (`python3 -I -S`) baixou novamente os cinco originais, gerou o ZIP (~54,7 MB) e passou pela retomada offline sem rede preservando todos os 44 arquivos (hashes, tamanhos e datas).

A coleção padrão agora tem **788 charts** (671 Pro Drums e 117 Drums comuns), mais a alternativa opcional de *Nightmare*. Receitas anteriores, correções do Onyx, cobertura histórica do Qobuz e estudos congelados foram preservados.

Fontes e reserva inspecionada estão no [relatório](reports/obkatiekat-kingslayer.csv); detalhes técnicos em [library-obkatiekat-kingslayer-verification.md](../docs/library-obkatiekat-kingslayer-verification.md). Execução nativa no Windows, Scan Songs, sincronismo percebido e teste nos pedais ainda dependem do seu resultado no jogo.

## Próxima sessão

```text
No projeto clone-hero-chart-midi, leia AGENTS.md, CODEX_KICKOFF.md, CONTEXT.md,
BACKLOG.md, lessons.md e .agents/skills/drum-audio-diagnostics/SKILL.md.
Leia song-library/OBKATIEKAT-KINGSLAYER.md e song-library/CONTINUACAO.md.
O lote 53 contém 4 faixas de bateria da OBKATIEKAT (BREAK, To the Hellfire,
A Match Into Water, Chu Chu Lovely) e a versão original de Kingslayer (Bring Me
The Horizon ft. Babymetal, Mrluigibear), todas Pro Drums / Expert. Três têm
bumbos opcionais confirmados (BREAK 108, To the Hellfire 1.322, Kingslayer 57).
Preserve o áudio/notas originais, receitas antigas, Nightmare opcional, correções
do Onyx e estudos congelados. A coleção padrão soma 788 charts. Consulte BACKLOG.md
DCF-LIB-025. Se o usuário pedir Undefeatable (SEGA SOUND TEAM / Sonic Frontiers),
baixe e inspecione os candidatos reais já listados na pesquisa antes de escolher.
```
