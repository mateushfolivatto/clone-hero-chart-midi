# Catálogo de músicas instaladas

Lista pesquisável no GitHub: [catalogo-instalado.csv](catalogo-instalado.csv).
Este arquivo registra apenas metadados relativos dentro de `Songs/` —
nenhum caminho pessoal do PC ou arquivo de áudio/chart é versionado.

## Resumo

- **Total de músicas instaladas:** 970
- **Artistas únicos (normalizados):** 151
- **Pro Drums confirmado:** 942
- **Drums comuns / sem Pro:** 0
- **Pro não verificado:** 28
- **Com bumbos 2x opcionais (Expert+):** 283
- **Duplicatas de chart (mesmo hash):** 0

## Pares com mesmo artista e título, mas charts diferentes

Estes pares foram preservados por terem charts/charters distintos; escolha manualmente caso queira manter apenas uma edição:

| Artista | Título | Charter | Duração | Bumbos base | 2x opcionais | Pasta |
| --- | --- | --- | --- | ---: | ---: | --- |
| Avenged Sevenfold | Nightmare | ImPhanty | 6:16 | 893 | 471 | `MixDrumRock - Lote 06/Avenged Sevenfold - Nightmare [4767c141]` |
| Avenged Sevenfold | Nightmare | Harmonix | 6:20 | 916 | 454 | `MixDrumRock - Nightmare 2x/Avenged Sevenfold - Nightmare - 2x Kick [65648a0a]` |
| Avenged Sevenfold | Shepherd of Fire | metalli3212 | 5:22 | 611 | 0 | `Complemento-antigas/Avenged Sevenfold - Shepherd of Fire/Avenged Sevenfold - Shepherd of Fire (Drums Only)` |
| Avenged Sevenfold | Shepherd of Fire | Harmonix | 4:59 | 535 | 56 | `MixDrumRock - Lote 48 - Avenged Sevenfold/Avenged Sevenfold - Shepherd of Fire [encore37]` |

## Quantidade por pasta

| Pasta | Músicas |
| --- | ---: |
| `Complemento-antigas` | 292 |
| `MixDrumRock - Drums - Lote 12` | 8 |
| `MixDrumRock - Drums - Lote 14 - League of Legends` | 2 |
| `MixDrumRock - Drums - Lote 16 - Imagine Dragons` | 2 |
| `MixDrumRock - Drums - Lote 18 - Semelhantes a Linkin Park` | 2 |
| `MixDrumRock - Drums - Lote 23 - Linkin Park` | 16 |
| `MixDrumRock - Drums - Lote 26 - Linkin Park` | 17 |
| `MixDrumRock - Drums - Lote 30 - Linkin Park` | 2 |
| `MixDrumRock - Drums - Lote 42 - The Strokes` | 2 |
| `MixDrumRock - Lote 02` | 25 |
| `MixDrumRock - Lote 03` | 25 |
| `MixDrumRock - Lote 04` | 25 |
| `MixDrumRock - Lote 05` | 25 |
| `MixDrumRock - Lote 06` | 25 |
| `MixDrumRock - Lote 07` | 25 |
| `MixDrumRock - Lote 08` | 25 |
| `MixDrumRock - Lote 09` | 25 |
| `MixDrumRock - Lote 10` | 25 |
| `MixDrumRock - Lote 11` | 20 |
| `MixDrumRock - Lote 13 - League of Legends` | 9 |
| `MixDrumRock - Lote 15 - Imagine Dragons` | 11 |
| `MixDrumRock - Lote 17 - Semelhantes a Linkin Park` | 19 |
| `MixDrumRock - Lote 19 - Linkin Park` | 25 |
| `MixDrumRock - Lote 20 - Linkin Park` | 25 |
| `MixDrumRock - Lote 21 - Linkin Park` | 25 |
| `MixDrumRock - Lote 22 - Linkin Park` | 1 |
| `MixDrumRock - Lote 24 - Linkin Park` | 25 |
| `MixDrumRock - Lote 25 - Linkin Park` | 17 |
| `MixDrumRock - Lote 27 - Linkin Park` | 25 |
| `MixDrumRock - Lote 28 - Linkin Park` | 25 |
| `MixDrumRock - Lote 29 - Linkin Park` | 4 |
| `MixDrumRock - Lote 31 - Skillet` | 13 |
| `MixDrumRock - Lote 41 - The Strokes` | 18 |
| `MixDrumRock - Lote 43 - Sonne` | 1 |
| `MixDrumRock - Lote 45 - Avenged Sevenfold` | 22 |
| `MixDrumRock - Lote 46 - Avenged Sevenfold` | 16 |
| `MixDrumRock - Lote 47 - Avenged Sevenfold` | 2 |
| `MixDrumRock - Lote 48 - Avenged Sevenfold` | 24 |
| `MixDrumRock - Lote 49 - Avenged Sevenfold` | 15 |
| `MixDrumRock - Lote 50 - Avenged Sevenfold` | 9 |
| `MixDrumRock - Lote 51 - Avenged Sevenfold - Ao vivo e extras` | 7 |
| `MixDrumRock - Lote 52 - Everlong e One Punch Man` | 2 |
| `MixDrumRock - Lote teste 01` | 12 |
| `MixDrumRock - Nightmare 2x` | 1 |
| `Pedidos` | 29 |

## Como consultar e atualizar

Verificar se uma música já está instalada (ou em alguma receita do repositório):

```text
uv --cache-dir .uv-cache run --locked python -m drumforge.library.catalog check --artist "Foo Fighters" --title "Everlong"
```

Atualizar o catálogo após adicionar músicas novas (ex.: em `Pedidos/`):

```text
uv --cache-dir .uv-cache run --locked python -m drumforge.library.catalog sync --songs-dir "<PASTA_SONGS>"
```

Notas sobre **dois pedais**: notas opcionais de Expert+ (`bumbos_2x_opcionais > 0`) exigem ativar **Modifiers → 2x Kick** no Clone Hero. Um valor `0` não prova redução para um pedal, pois algumas edições gravam todos os bumbos como notas comuns.
