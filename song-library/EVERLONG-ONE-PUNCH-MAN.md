# Everlong e One Punch Man — lote 52

O lote **52** contém duas músicas novas em **Pro Drums / Expert**:

| Música | Artista | Chart | Dois pedais |
| --- | --- | --- | --- |
| [Everlong](https://drive.google.com/file/d/1FzZn6tUvb11I5dEfenjOGNG1pmcdDONW/view) | Foo Fighters | Harmonix | Não confirmado |
| [The Hero!! (Ikareru Kobushi ni Hi wo Tsukero)](https://drive.google.com/file/d/1QnJN5dJsYIXPnjrvtXyIJygv0kyGU2-W/view) | Jam Project | Ghostbyob, GMP50 | Não confirmado |

**THE HERO!! é a abertura da primeira temporada de One Punch Man.** No jogo,
procure por **The Hero!!** ou **Jam Project**. Everlong aparece em Foo Fighters.

Dois pedais foram priorizados na pesquisa. Três fontes de Everlong têm 571
bumbos cada, sem extras; a fonte escolhida de The Hero!! tem 580, também sem extras.
Não foi encontrada declaração verificável de 2x completo nessas edições.
**Modifiers → 2x Kick** mostra notas opcionais já existentes; a inspeção encontrou
zero nessas fontes. Os bumbos e os áudios originais foram preservados.

## Usar o ZIP entregue na conversa

O ZIP tem cerca de **23 MB** e contém as pastas prontas, sem outros ZIPs internos.
Extraia-o e copie a pasta **MixDrumRock - Lote 52 - Everlong e One Punch Man**,
de dentro de `Songs`, para a biblioteca configurada no Clone Hero. Execute
**Scan Songs** e selecione **Pro Drums / Expert**.

Instale uma única cópia do lote. Mantenha o ZIP, Downloads e backups fora das
pastas escaneadas. O ZIP da conversa é uma cópia temporária da máquina; o comando
abaixo permite reconstruí-lo no PC quando essa cópia não estiver mais disponível.

## Baixar novamente pelo PowerShell

Este bloco baixa **somente o lote 52**. Requer Python 3.11 ou mais recente;
reserve **1 GB livre**. As duas fontes são nativas (SNG e ZIP), restauradas pelo
Python sem conversão pelo Onyx. Não exige uv, FFmpeg, Mido, login ou administrador.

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
    $lote = $indice.batches | Where-Object { $_.number -eq 52 }
    if (-not $lote -or $lote.manifest -ne 'collection_52.json') { throw 'Lote 52 nao encontrado. Atualize e tente novamente.' }
    Invoke-WebRequest -Uri "$base/$($lote.manifest)" -OutFile (Join-Path $baixador $lote.manifest) -UseBasicParsing
    py -3 (Join-Path $baixador 'recover_pilot.py') --restante --lote 52 --destino $pasta
    if ($LASTEXITCODE -ne 0) { throw 'Ha pendencias ou a execucao foi interrompida. Execute novamente para retomar.' }
    Invoke-Item (Join-Path $pasta 'Songs')
}
```

Copie a pasta do lote que será aberta para a Songs do jogo. Você também pode
extrair o ZIP criado em `Downloads\CH-Pedidos`; escolha uma forma para instalar
cada música uma vez. O mesmo bloco retoma downloads e preserva arquivos editados.
Falhas de acesso ficam explícitas para nova tentativa.

## Verificação e coleção

As duas músicas não aparecem nos lotes anteriores do projeto. Foram conferidos
15 arquivos, nove áudios completos e 4.286 notas Expert básicas. A recuperação
isolada baixou novamente os dois originais e passou pela conferência dos arquivos,
do ZIP e da retomada offline, preservando hashes, tamanhos e datas de modificação.

A coleção padrão agora tem **783 charts**, mais a alternativa opcional de
Nightmare. Receitas anteriores, correções do Onyx, cobertura histórica do Qobuz
e estudos de áudio foram preservados. Cópias instaladas por fora do projeto ainda
podem aparecer como repetidas; a conferência pelo log do jogo continua disponível.

Fontes e reservas inspecionadas estão no
[relatório](reports/everlong-one-punch-man.csv); os detalhes estão na
[verificação técnica](../docs/library-everlong-one-punch-man-verification.md).
Execução nativa no Windows, Scan Songs, sincronismo percebido e teste nos pedais
ainda precisam do seu resultado. Conferência de arquivos não mede precisão acústica.

## Próxima sessão

```text
No projeto clone-hero-chart-midi, leia AGENTS.md, CODEX_KICKOFF.md, CONTEXT.md,
BACKLOG.md, lessons.md e .agents/skills/drum-audio-diagnostics/SKILL.md.
Leia song-library/EVERLONG-ONE-PUNCH-MAN.md e song-library/CONTINUACAO.md.
O lote 52 contém Everlong (Foo Fighters, Harmonix) e The Hero!! (Jam Project,
abertura da primeira temporada de One Punch Man, Ghostbyob/GMP50).
Ambas são Pro Drums / Expert, com 2x não confirmado e nenhum bumbo inventado.
Preserve o áudio/notas de cada fonte, todas as receitas antigas, Nightmare
opcional, correções do Onyx e estudos congelados. A coleção tem 783 charts
padrão, mais Nightmare opcional. Consulte BACKLOG.md DCF-LIB-021.
Analise o resultado do usuário no Windows/Scan Songs e eventuais logs sem
publicar caminhos pessoais. Não declare sincronismo ou aceitação no jogo sem
o teste do usuário. O comando seletivo do guia reconstrói somente o lote 52.
```
