<!-- lawwatch: written from data/checks by the check trail; edit the records, not this page -->

# Monitorovanie: čo sa číta a čo z toho vyplynulo

[English](README.en.md)

Ako global-law monitoruje všetky krajiny: [global-law monitoring/](https://github.com/lexifina/global-law/tree/main/monitoring). Táto stránka robí to isté len pre Slovensko: každé čítanie oficiálneho zdroja, kedy prebehlo a čo z neho vyplynulo (pridané, zmenené a zrušené predpisy). Strojovo čitateľná podoba je v [data/checks/](../data/checks/) (JSON Lines, schéma `lexifina-check/1`), v `git log` ako commity `Kind: check` a po mesiacoch v [checks/](checks/).

**Posledná kontrola:** 2026-12-22 15:13 UTC, Banská Bystrica: register všeobecne záväzných nariadení (VZN): prečítané adresy: 17; pridané 0, zmenené 0, zrušené 0; kontrola zlyhala; nezverejnené 154, z toho bez dôvodu 0. Príznaky: `publish-lag`.

## Zdroje

| Zdroj | Priečinky | Ako často | Posledná úspešná kontrola | Posledný výsledok | Stav |
| --- | --- | --- | --- | --- | --- |
| [Slov-Lex: Zbierka zákonov](https://www.slov-lex.sk/ezbierky/pravne-predpisy) | `zz/`, `zb/`, `constitution/ustava/`, `volebny-zakon/` | denne | 2026-11-23 16:36 UTC | kontrola zlyhala | sledovaný: Slov-Lex nemá otvorené dáta, RSS ani zoznam ELI; toto je zoznam, z ktorého čerpá jeho vlastné vyhľadávanie |
| [Slov-Lex: Register opatrení](https://www.slov-lex.sk/ezbierky/chronologicky-register-opatreni) | `ro/` | denne | 2026-12-22 05:25 UTC | našli sa zmeny | sledovaný |
| [Bratislava: register všeobecne záväzných nariadení (VZN)](https://bratislava.sk/vzn) | `local/bratislava/` | denne | 2026-12-22 05:26 UTC | bez zmeny | sledovaný |
| [Žilina: register všeobecne záväzných nariadení (VZN)](https://zilina.sk/mesto-zilina/sprava-mesta/legislativa/vseobecne-zavazne-nariadenia/) | `local/zilina/` | denne | 2026-12-10 11:14 UTC | kontrola zlyhala | sledovaný |
| [Banská Bystrica: register všeobecne záväzných nariadení (VZN)](https://www.banskabystrica.sk/vzn/) | `local/banskabystrica/` | denne | 2026-12-10 11:14 UTC | kontrola zlyhala | sledovaný |
| [Nitra: register všeobecne záväzných nariadení (VZN)](https://nitra.sk/vzn/) | `local/nitra/` | denne | 2026-12-22 05:29 UTC | bez zmeny | sledovaný: zoznam neuvádza dni platnosti (mesto ich uvádza na stránke každého záznamu): vidno len zmenené a nové záznamy |

## Posledných 30 dní

| Začiatok (UTC) | Zdroj | Prečítané | Pridané | Zmenené | Zrušené | Nezverejnené (bez dôvodu) | Výsledok | Commity |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| [2026-12-22 15:13](checks/2026-12.md#sk-banskabystrica-vzn-20261222t151320z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 15:12](checks/2026-12.md#sk-zilina-vzn-20261222t151214z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 15:04](checks/2026-12.md#sk-slov-lex-zz-20261222t150435z) | slov-lex-zz | 436 | 0 | 0 | 0 | 207 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 14:13](checks/2026-12.md#sk-banskabystrica-vzn-20261222t141330z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 14:12](checks/2026-12.md#sk-zilina-vzn-20261222t141221z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 14:04](checks/2026-12.md#sk-slov-lex-zz-20261222t140440z) | slov-lex-zz | 436 | 0 | 0 | 0 | 207 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 13:13](checks/2026-12.md#sk-banskabystrica-vzn-20261222t131317z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 13:12](checks/2026-12.md#sk-zilina-vzn-20261222t131212z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 13:04](checks/2026-12.md#sk-slov-lex-zz-20261222t130435z) | slov-lex-zz | 436 | 0 | 0 | 0 | 207 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 12:13](checks/2026-12.md#sk-banskabystrica-vzn-20261222t121318z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 12:12](checks/2026-12.md#sk-zilina-vzn-20261222t121213z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 12:04](checks/2026-12.md#sk-slov-lex-zz-20261222t120435z) | slov-lex-zz | 436 | 0 | 0 | 0 | 207 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 11:13](checks/2026-12.md#sk-banskabystrica-vzn-20261222t111323z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 11:12](checks/2026-12.md#sk-zilina-vzn-20261222t111215z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 11:04](checks/2026-12.md#sk-slov-lex-zz-20261222t110435z) | slov-lex-zz | 436 | 0 | 0 | 0 | 207 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 10:13](checks/2026-12.md#sk-banskabystrica-vzn-20261222t101323z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 10:12](checks/2026-12.md#sk-zilina-vzn-20261222t101214z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 10:04](checks/2026-12.md#sk-slov-lex-zz-20261222t100435z) | slov-lex-zz | 436 | 0 | 0 | 0 | 207 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 09:13](checks/2026-12.md#sk-banskabystrica-vzn-20261222t091320z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 09:12](checks/2026-12.md#sk-zilina-vzn-20261222t091213z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 09:04](checks/2026-12.md#sk-slov-lex-zz-20261222t090435z) | slov-lex-zz | 436 | 0 | 0 | 0 | 207 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 08:13](checks/2026-12.md#sk-banskabystrica-vzn-20261222t081321z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 08:12](checks/2026-12.md#sk-zilina-vzn-20261222t081215z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 08:04](checks/2026-12.md#sk-slov-lex-zz-20261222t080435z) | slov-lex-zz | 436 | 0 | 0 | 0 | 207 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 05:27](checks/2026-12.md#sk-nitra-vzn-20261222t052726z) | nitra-vzn | 132 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-22 05:27](checks/2026-12.md#sk-banskabystrica-vzn-20261222t052711z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 05:26](checks/2026-12.md#sk-zilina-vzn-20261222t052605z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-22 05:25](checks/2026-12.md#sk-bratislava-vzn-20261222t052535z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-22 05:23](checks/2026-12.md#sk-slov-lex-op-20261222t052312z) | slov-lex-op | 141 | 1 | 0 | 0 | 6 (0) | našli sa zmeny `verify-differ` | — |
| [2026-12-22 05:15](checks/2026-12.md#sk-slov-lex-zz-20261222t051530z) | slov-lex-zz | 436 | 13 | 15 | 0 | 207 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 15:13](checks/2026-12.md#sk-banskabystrica-vzn-20261221t151317z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 15:12](checks/2026-12.md#sk-zilina-vzn-20261221t151211z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 15:04](checks/2026-12.md#sk-slov-lex-zz-20261221t150434z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 14:13](checks/2026-12.md#sk-banskabystrica-vzn-20261221t141323z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 14:12](checks/2026-12.md#sk-zilina-vzn-20261221t141213z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 14:04](checks/2026-12.md#sk-slov-lex-zz-20261221t140439z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 13:13](checks/2026-12.md#sk-banskabystrica-vzn-20261221t131352z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 13:12](checks/2026-12.md#sk-zilina-vzn-20261221t131246z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 13:04](checks/2026-12.md#sk-slov-lex-zz-20261221t130434z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 12:13](checks/2026-12.md#sk-banskabystrica-vzn-20261221t121317z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 12:12](checks/2026-12.md#sk-zilina-vzn-20261221t121210z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 12:04](checks/2026-12.md#sk-slov-lex-zz-20261221t120434z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 11:13](checks/2026-12.md#sk-banskabystrica-vzn-20261221t111315z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 11:12](checks/2026-12.md#sk-zilina-vzn-20261221t111209z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 11:04](checks/2026-12.md#sk-slov-lex-zz-20261221t110435z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 10:13](checks/2026-12.md#sk-banskabystrica-vzn-20261221t101317z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 10:12](checks/2026-12.md#sk-zilina-vzn-20261221t101206z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 10:04](checks/2026-12.md#sk-slov-lex-zz-20261221t100434z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 09:13](checks/2026-12.md#sk-banskabystrica-vzn-20261221t091320z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 09:12](checks/2026-12.md#sk-zilina-vzn-20261221t091215z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 09:04](checks/2026-12.md#sk-slov-lex-zz-20261221t090439z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 08:13](checks/2026-12.md#sk-banskabystrica-vzn-20261221t081320z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 08:12](checks/2026-12.md#sk-zilina-vzn-20261221t081214z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 08:04](checks/2026-12.md#sk-slov-lex-zz-20261221t080436z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 05:27](checks/2026-12.md#sk-nitra-vzn-20261221t052743z) | nitra-vzn | 132 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-21 05:27](checks/2026-12.md#sk-banskabystrica-vzn-20261221t052727z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 05:26](checks/2026-12.md#sk-zilina-vzn-20261221t052622z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-21 05:25](checks/2026-12.md#sk-bratislava-vzn-20261221t052545z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-21 05:23](checks/2026-12.md#sk-slov-lex-op-20261221t052306z) | slov-lex-op | 144 | 0 | 0 | 0 | 5 (0) | bez zmeny | — |
| [2026-12-21 05:15](checks/2026-12.md#sk-slov-lex-zz-20261221t051529z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 16:57](checks/2026-12.md#sk-banskabystrica-vzn-20261220t165732z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 16:56](checks/2026-12.md#sk-zilina-vzn-20261220t165623z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 16:48](checks/2026-12.md#sk-slov-lex-zz-20261220t164844z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 12:25](checks/2026-12.md#sk-banskabystrica-vzn-20261220t122526z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 12:23](checks/2026-12.md#sk-zilina-vzn-20261220t122331z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 12:14](checks/2026-12.md#sk-slov-lex-zz-20261220t121424z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 10:52](checks/2026-12.md#sk-banskabystrica-vzn-20261220t105220z) | banskabystrica-vzn | 0 | 0 | 0 | 0 | 0 (0) | kontrola zlyhala | — |
| [2026-12-20 09:12](checks/2026-12.md#sk-zilina-vzn-20261220t091223z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 09:04](checks/2026-12.md#sk-slov-lex-zz-20261220t090436z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 05:22](checks/2026-12.md#sk-nitra-vzn-20261220t052230z) | nitra-vzn | 132 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-20 05:22](checks/2026-12.md#sk-banskabystrica-vzn-20261220t052213z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 05:21](checks/2026-12.md#sk-zilina-vzn-20261220t052109z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-20 05:20](checks/2026-12.md#sk-bratislava-vzn-20261220t052041z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-20 05:18](checks/2026-12.md#sk-slov-lex-op-20261220t051818z) | slov-lex-op | 141 | 0 | 0 | 0 | 5 (0) | bez zmeny `verify-differ` | — |
| [2026-12-20 05:10](checks/2026-12.md#sk-slov-lex-zz-20261220t051043z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 15:13](checks/2026-12.md#sk-banskabystrica-vzn-20261219t151338z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 15:12](checks/2026-12.md#sk-zilina-vzn-20261219t151227z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 15:04](checks/2026-12.md#sk-slov-lex-zz-20261219t150441z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 13:53](checks/2026-12.md#sk-banskabystrica-vzn-20261219t135350z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 13:52](checks/2026-12.md#sk-zilina-vzn-20261219t135241z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 13:44](checks/2026-12.md#sk-slov-lex-zz-20261219t134457z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 11:13](checks/2026-12.md#sk-banskabystrica-vzn-20261219t111319z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 11:12](checks/2026-12.md#sk-zilina-vzn-20261219t111215z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 11:04](checks/2026-12.md#sk-slov-lex-zz-20261219t110436z) | slov-lex-zz | 430 | 0 | 0 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 10:13](checks/2026-12.md#sk-banskabystrica-vzn-20261219t101322z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 10:12](checks/2026-12.md#sk-zilina-vzn-20261219t101213z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 10:04](checks/2026-12.md#sk-slov-lex-zz-20261219t100436z) | slov-lex-zz | 430 | 0 | 3 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 09:13](checks/2026-12.md#sk-banskabystrica-vzn-20261219t091317z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 09:12](checks/2026-12.md#sk-zilina-vzn-20261219t091213z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 09:04](checks/2026-12.md#sk-slov-lex-zz-20261219t090436z) | slov-lex-zz | 430 | 0 | 15 | 0 | 194 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 08:13](checks/2026-12.md#sk-banskabystrica-vzn-20261219t081322z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 08:12](checks/2026-12.md#sk-zilina-vzn-20261219t081218z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 08:04](checks/2026-12.md#sk-slov-lex-zz-20261219t080436z) | slov-lex-zz | 427 | 0 | 23 | 1 | 193 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 05:26](checks/2026-12.md#sk-nitra-vzn-20261219t052652z) | nitra-vzn | 132 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-19 05:26](checks/2026-12.md#sk-banskabystrica-vzn-20261219t052635z) | banskabystrica-vzn | 17 | 0 | 2 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 05:25](checks/2026-12.md#sk-zilina-vzn-20261219t052529z) | zilina-vzn | 57 | 0 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-19 05:24](checks/2026-12.md#sk-bratislava-vzn-20261219t052456z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-19 05:22](checks/2026-12.md#sk-slov-lex-op-20261219t052232z) | slov-lex-op | 141 | 0 | 0 | 0 | 5 (0) | bez zmeny | — |
| [2026-12-19 05:15](checks/2026-12.md#sk-slov-lex-zz-20261219t051506z) | slov-lex-zz | 411 | 10 | 0 | 0 | 189 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 12:13](checks/2026-12.md#sk-banskabystrica-vzn-20261218t121300z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 12:11](checks/2026-12.md#sk-zilina-vzn-20261218t121156z) | zilina-vzn | 57 | 4 | 0 | 0 | 158 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 12:04](checks/2026-12.md#sk-slov-lex-zz-20261218t120436z) | slov-lex-zz | 405 | 0 | 0 | 0 | 179 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 11:13](checks/2026-12.md#sk-banskabystrica-vzn-20261218t111324z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 11:12](checks/2026-12.md#sk-zilina-vzn-20261218t111219z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 11:04](checks/2026-12.md#sk-slov-lex-zz-20261218t110447z) | slov-lex-zz | 405 | 0 | 0 | 0 | 179 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 09:12](checks/2026-12.md#sk-banskabystrica-vzn-20261218t091256z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 09:11](checks/2026-12.md#sk-zilina-vzn-20261218t091151z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 09:04](checks/2026-12.md#sk-slov-lex-zz-20261218t090436z) | slov-lex-zz | 405 | 0 | 0 | 0 | 179 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 08:12](checks/2026-12.md#sk-banskabystrica-vzn-20261218t081256z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 08:11](checks/2026-12.md#sk-zilina-vzn-20261218t081150z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 08:04](checks/2026-12.md#sk-slov-lex-zz-20261218t080436z) | slov-lex-zz | 405 | 0 | 16 | 0 | 179 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 05:29](checks/2026-12.md#sk-nitra-vzn-20261218t052906z) | nitra-vzn | 131 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-18 05:28](checks/2026-12.md#sk-banskabystrica-vzn-20261218t052830z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 05:27](checks/2026-12.md#sk-zilina-vzn-20261218t052722z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-18 05:26](checks/2026-12.md#sk-bratislava-vzn-20261218t052640z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-18 05:24](checks/2026-12.md#sk-slov-lex-op-20261218t052412z) | slov-lex-op | 141 | 1 | 0 | 0 | 5 (0) | našli sa zmeny | — |
| [2026-12-18 05:15](checks/2026-12.md#sk-slov-lex-zz-20261218t051517z) | slov-lex-zz | 405 | 10 | 0 | 0 | 179 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 15:13](checks/2026-12.md#sk-banskabystrica-vzn-20261217t151316z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 15:12](checks/2026-12.md#sk-zilina-vzn-20261217t151208z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 15:04](checks/2026-12.md#sk-slov-lex-zz-20261217t150438z) | slov-lex-zz | 403 | 0 | 0 | 0 | 169 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 14:15](checks/2026-12.md#sk-banskabystrica-vzn-20261217t141535z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 14:14](checks/2026-12.md#sk-zilina-vzn-20261217t141431z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 14:04](checks/2026-12.md#sk-slov-lex-zz-20261217t140441z) | slov-lex-zz | 403 | 0 | 0 | 0 | 169 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 13:13](checks/2026-12.md#sk-banskabystrica-vzn-20261217t131310z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 13:12](checks/2026-12.md#sk-zilina-vzn-20261217t131206z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 13:04](checks/2026-12.md#sk-slov-lex-zz-20261217t130442z) | slov-lex-zz | 403 | 0 | 0 | 0 | 168 (0) | kontrola zlyhala | — |
| [2026-12-17 12:13](checks/2026-12.md#sk-banskabystrica-vzn-20261217t121304z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 12:11](checks/2026-12.md#sk-zilina-vzn-20261217t121159z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 12:04](checks/2026-12.md#sk-slov-lex-zz-20261217t120437z) | slov-lex-zz | 403 | 0 | 0 | 0 | 168 (0) | kontrola zlyhala | — |
| [2026-12-17 11:13](checks/2026-12.md#sk-banskabystrica-vzn-20261217t111311z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 11:12](checks/2026-12.md#sk-zilina-vzn-20261217t111206z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 11:04](checks/2026-12.md#sk-slov-lex-zz-20261217t110444z) | slov-lex-zz | 403 | 0 | 1 | 0 | 168 (0) | kontrola zlyhala | — |
| [2026-12-17 10:13](checks/2026-12.md#sk-banskabystrica-vzn-20261217t101318z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 10:12](checks/2026-12.md#sk-zilina-vzn-20261217t101207z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 10:04](checks/2026-12.md#sk-slov-lex-zz-20261217t100440z) | slov-lex-zz | 403 | 0 | 0 | 0 | 168 (0) | kontrola zlyhala | — |
| [2026-12-17 09:27](checks/2026-12.md#sk-banskabystrica-vzn-20261217t092703z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 09:26](checks/2026-12.md#sk-zilina-vzn-20261217t092600z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 09:18](checks/2026-12.md#sk-slov-lex-zz-20261217t091839z) | slov-lex-zz | 403 | 0 | 8 | 0 | 168 (0) | kontrola zlyhala | — |
| [2026-12-17 05:26](checks/2026-12.md#sk-nitra-vzn-20261217t052619z) | nitra-vzn | 131 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-17 05:26](checks/2026-12.md#sk-banskabystrica-vzn-20261217t052604z) | banskabystrica-vzn | 17 | 2 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 05:24](checks/2026-12.md#sk-zilina-vzn-20261217t052458z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-17 05:24](checks/2026-12.md#sk-bratislava-vzn-20261217t052422z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-17 05:21](checks/2026-12.md#sk-slov-lex-op-20261217t052156z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-17 05:14](checks/2026-12.md#sk-slov-lex-zz-20261217t051449z) | slov-lex-zz | 395 | 11 | 0 | 0 | 165 (0) | kontrola zlyhala | — |
| [2026-12-16 15:12](checks/2026-12.md#sk-banskabystrica-vzn-20261216t151248z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 15:11](checks/2026-12.md#sk-zilina-vzn-20261216t151141z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 15:04](checks/2026-12.md#sk-slov-lex-zz-20261216t150437z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-16 14:13](checks/2026-12.md#sk-banskabystrica-vzn-20261216t141303z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 14:11](checks/2026-12.md#sk-zilina-vzn-20261216t141157z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 14:04](checks/2026-12.md#sk-slov-lex-zz-20261216t140441z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-16 13:12](checks/2026-12.md#sk-banskabystrica-vzn-20261216t131241z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 13:11](checks/2026-12.md#sk-zilina-vzn-20261216t131136z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 13:04](checks/2026-12.md#sk-slov-lex-zz-20261216t130439z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-16 12:13](checks/2026-12.md#sk-banskabystrica-vzn-20261216t121304z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 12:11](checks/2026-12.md#sk-zilina-vzn-20261216t121158z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 12:04](checks/2026-12.md#sk-slov-lex-zz-20261216t120437z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-16 11:12](checks/2026-12.md#sk-banskabystrica-vzn-20261216t111245z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 11:11](checks/2026-12.md#sk-zilina-vzn-20261216t111140z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 11:04](checks/2026-12.md#sk-slov-lex-zz-20261216t110437z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-16 10:12](checks/2026-12.md#sk-banskabystrica-vzn-20261216t101242z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 10:11](checks/2026-12.md#sk-zilina-vzn-20261216t101136z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 10:04](checks/2026-12.md#sk-slov-lex-zz-20261216t100437z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-16 09:12](checks/2026-12.md#sk-banskabystrica-vzn-20261216t091247z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 09:11](checks/2026-12.md#sk-zilina-vzn-20261216t091143z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 09:04](checks/2026-12.md#sk-slov-lex-zz-20261216t090440z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-16 08:12](checks/2026-12.md#sk-banskabystrica-vzn-20261216t081247z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 08:11](checks/2026-12.md#sk-zilina-vzn-20261216t081143z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 08:04](checks/2026-12.md#sk-slov-lex-zz-20261216t080438z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-16 05:26](checks/2026-12.md#sk-nitra-vzn-20261216t052619z) | nitra-vzn | 131 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-16 05:26](checks/2026-12.md#sk-banskabystrica-vzn-20261216t052604z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 05:24](checks/2026-12.md#sk-zilina-vzn-20261216t052456z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-16 05:24](checks/2026-12.md#sk-bratislava-vzn-20261216t052421z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-16 05:21](checks/2026-12.md#sk-slov-lex-op-20261216t052147z) | slov-lex-op | 144 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-16 05:14](checks/2026-12.md#sk-slov-lex-zz-20261216t051447z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-15 15:12](checks/2026-12.md#sk-banskabystrica-vzn-20261215t151239z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 15:11](checks/2026-12.md#sk-zilina-vzn-20261215t151136z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 15:04](checks/2026-12.md#sk-slov-lex-zz-20261215t150436z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-15 14:12](checks/2026-12.md#sk-banskabystrica-vzn-20261215t141244z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 14:11](checks/2026-12.md#sk-zilina-vzn-20261215t141141z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 14:04](checks/2026-12.md#sk-slov-lex-zz-20261215t140436z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-15 13:12](checks/2026-12.md#sk-banskabystrica-vzn-20261215t131242z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 13:11](checks/2026-12.md#sk-zilina-vzn-20261215t131139z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 13:04](checks/2026-12.md#sk-slov-lex-zz-20261215t130437z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-15 12:12](checks/2026-12.md#sk-banskabystrica-vzn-20261215t121250z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 12:11](checks/2026-12.md#sk-zilina-vzn-20261215t121146z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 12:04](checks/2026-12.md#sk-slov-lex-zz-20261215t120439z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-15 11:12](checks/2026-12.md#sk-banskabystrica-vzn-20261215t111245z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 11:11](checks/2026-12.md#sk-zilina-vzn-20261215t111141z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 11:04](checks/2026-12.md#sk-slov-lex-zz-20261215t110437z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-15 10:37](checks/2026-12.md#sk-banskabystrica-vzn-20261215t103754z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 10:36](checks/2026-12.md#sk-zilina-vzn-20261215t103650z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 10:04](checks/2026-12.md#sk-slov-lex-zz-20261215t100436z) | slov-lex-zz | 391 | 0 | 1 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-15 09:12](checks/2026-12.md#sk-banskabystrica-vzn-20261215t091242z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 09:11](checks/2026-12.md#sk-zilina-vzn-20261215t091133z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 09:04](checks/2026-12.md#sk-slov-lex-zz-20261215t090436z) | slov-lex-zz | 389 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-15 05:27](checks/2026-12.md#sk-nitra-vzn-20261215t052734z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-15 05:27](checks/2026-12.md#sk-banskabystrica-vzn-20261215t052718z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 05:26](checks/2026-12.md#sk-zilina-vzn-20261215t052614z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-15 05:25](checks/2026-12.md#sk-bratislava-vzn-20261215t052545z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-15 05:23](checks/2026-12.md#sk-slov-lex-op-20261215t052320z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny `verify-differ` `audit-disagrees` | — |
| [2026-12-15 05:16](checks/2026-12.md#sk-slov-lex-zz-20261215t051617z) | slov-lex-zz | 389 | 1 | 2 | 0 | 154 (0) | kontrola zlyhala | — |
| [2026-12-14 15:12](checks/2026-12.md#sk-banskabystrica-vzn-20261214t151244z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 15:11](checks/2026-12.md#sk-zilina-vzn-20261214t151123z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 15:04](checks/2026-12.md#sk-slov-lex-zz-20261214t150437z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-14 14:12](checks/2026-12.md#sk-banskabystrica-vzn-20261214t141241z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 14:11](checks/2026-12.md#sk-zilina-vzn-20261214t141130z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 14:04](checks/2026-12.md#sk-slov-lex-zz-20261214t140437z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-14 13:12](checks/2026-12.md#sk-banskabystrica-vzn-20261214t131244z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 13:11](checks/2026-12.md#sk-zilina-vzn-20261214t131133z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 13:04](checks/2026-12.md#sk-slov-lex-zz-20261214t130441z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-14 12:12](checks/2026-12.md#sk-banskabystrica-vzn-20261214t121238z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 12:11](checks/2026-12.md#sk-zilina-vzn-20261214t121129z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 12:04](checks/2026-12.md#sk-slov-lex-zz-20261214t120438z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-14 11:12](checks/2026-12.md#sk-banskabystrica-vzn-20261214t111238z) | banskabystrica-vzn | 18 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 11:11](checks/2026-12.md#sk-zilina-vzn-20261214t111126z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 11:04](checks/2026-12.md#sk-slov-lex-zz-20261214t110438z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-14 10:42](checks/2026-12.md#sk-banskabystrica-vzn-20261214t104217z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 10:41](checks/2026-12.md#sk-zilina-vzn-20261214t104109z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 10:34](checks/2026-12.md#sk-slov-lex-zz-20261214t103422z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-14 09:12](checks/2026-12.md#sk-banskabystrica-vzn-20261214t091230z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 09:11](checks/2026-12.md#sk-zilina-vzn-20261214t091125z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 09:04](checks/2026-12.md#sk-slov-lex-zz-20261214t090437z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-14 08:12](checks/2026-12.md#sk-banskabystrica-vzn-20261214t081222z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 08:11](checks/2026-12.md#sk-zilina-vzn-20261214t081118z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 08:04](checks/2026-12.md#sk-slov-lex-zz-20261214t080440z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-14 05:31](checks/2026-12.md#sk-nitra-vzn-20261214t053156z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-14 05:31](checks/2026-12.md#sk-banskabystrica-vzn-20261214t053141z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 05:30](checks/2026-12.md#sk-zilina-vzn-20261214t053034z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-14 05:30](checks/2026-12.md#sk-bratislava-vzn-20261214t053000z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-14 05:27](checks/2026-12.md#sk-slov-lex-op-20261214t052731z) | slov-lex-op | 144 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-14 05:20](checks/2026-12.md#sk-slov-lex-zz-20261214t052049z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-13 15:12](checks/2026-12.md#sk-banskabystrica-vzn-20261213t151237z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-13 15:11](checks/2026-12.md#sk-zilina-vzn-20261213t151127z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-13 15:04](checks/2026-12.md#sk-slov-lex-zz-20261213t150436z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-13 14:12](checks/2026-12.md#sk-banskabystrica-vzn-20261213t141241z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-13 14:11](checks/2026-12.md#sk-zilina-vzn-20261213t141131z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-13 14:04](checks/2026-12.md#sk-slov-lex-zz-20261213t140440z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-13 13:12](checks/2026-12.md#sk-banskabystrica-vzn-20261213t131245z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-13 13:11](checks/2026-12.md#sk-zilina-vzn-20261213t131134z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-13 13:04](checks/2026-12.md#sk-slov-lex-zz-20261213t130443z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-13 12:12](checks/2026-12.md#sk-banskabystrica-vzn-20261213t121243z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-13 12:11](checks/2026-12.md#sk-zilina-vzn-20261213t121135z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-13 12:04](checks/2026-12.md#sk-slov-lex-zz-20261213t120442z) | slov-lex-zz | 373 | 0 | 0 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-13 05:25](checks/2026-12.md#sk-nitra-vzn-20261213t052526z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-13 05:25](checks/2026-12.md#sk-banskabystrica-vzn-20261213t052510z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-13 05:24](checks/2026-12.md#sk-zilina-vzn-20261213t052403z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-13 05:23](checks/2026-12.md#sk-bratislava-vzn-20261213t052333z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-13 05:21](checks/2026-12.md#sk-slov-lex-op-20261213t052107z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny `verify-differ` | — |
| [2026-12-13 05:14](checks/2026-12.md#sk-slov-lex-zz-20261213t051437z) | slov-lex-zz | 356 | 0 | 2 | 0 | 151 (0) | kontrola zlyhala | — |
| [2026-12-12 15:14](checks/2026-12.md#sk-banskabystrica-vzn-20261212t151412z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 15:13](checks/2026-12.md#sk-zilina-vzn-20261212t151308z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 15:04](checks/2026-12.md#sk-slov-lex-zz-20261212t150436z) | slov-lex-zz | 479 | 0 | 0 | 0 | 150 (0) | kontrola zlyhala | — |
| [2026-12-12 14:14](checks/2026-12.md#sk-banskabystrica-vzn-20261212t141414z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 14:13](checks/2026-12.md#sk-zilina-vzn-20261212t141308z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 14:04](checks/2026-12.md#sk-slov-lex-zz-20261212t140436z) | slov-lex-zz | 479 | 0 | 0 | 0 | 150 (0) | kontrola zlyhala | — |
| [2026-12-12 13:14](checks/2026-12.md#sk-banskabystrica-vzn-20261212t131418z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 13:13](checks/2026-12.md#sk-zilina-vzn-20261212t131314z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 13:04](checks/2026-12.md#sk-slov-lex-zz-20261212t130443z) | slov-lex-zz | 479 | 0 | 0 | 0 | 150 (0) | kontrola zlyhala | — |
| [2026-12-12 12:14](checks/2026-12.md#sk-banskabystrica-vzn-20261212t121411z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 12:13](checks/2026-12.md#sk-zilina-vzn-20261212t121307z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 12:04](checks/2026-12.md#sk-slov-lex-zz-20261212t120438z) | slov-lex-zz | 479 | 0 | 0 | 0 | 150 (0) | kontrola zlyhala | — |
| [2026-12-12 11:14](checks/2026-12.md#sk-banskabystrica-vzn-20261212t111421z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 11:13](checks/2026-12.md#sk-zilina-vzn-20261212t111316z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 11:04](checks/2026-12.md#sk-slov-lex-zz-20261212t110438z) | slov-lex-zz | 479 | 0 | 0 | 0 | 150 (0) | kontrola zlyhala | — |
| [2026-12-12 10:14](checks/2026-12.md#sk-banskabystrica-vzn-20261212t101410z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 10:13](checks/2026-12.md#sk-zilina-vzn-20261212t101300z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 10:04](checks/2026-12.md#sk-slov-lex-zz-20261212t100436z) | slov-lex-zz | 479 | 0 | 1 | 0 | 150 (0) | kontrola zlyhala | — |
| [2026-12-12 09:14](checks/2026-12.md#sk-banskabystrica-vzn-20261212t091410z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 09:13](checks/2026-12.md#sk-zilina-vzn-20261212t091305z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 09:04](checks/2026-12.md#sk-slov-lex-zz-20261212t090436z) | slov-lex-zz | 479 | 0 | 0 | 0 | 150 (0) | kontrola zlyhala | — |
| [2026-12-12 08:14](checks/2026-12.md#sk-banskabystrica-vzn-20261212t081411z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 08:13](checks/2026-12.md#sk-zilina-vzn-20261212t081308z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 08:04](checks/2026-12.md#sk-slov-lex-zz-20261212t080436z) | slov-lex-zz | 479 | 0 | 0 | 0 | 150 (0) | kontrola zlyhala | — |
| [2026-12-12 05:29](checks/2026-12.md#sk-nitra-vzn-20261212t052940z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-12 05:29](checks/2026-12.md#sk-banskabystrica-vzn-20261212t052924z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 05:28](checks/2026-12.md#sk-zilina-vzn-20261212t052818z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-12 05:27](checks/2026-12.md#sk-bratislava-vzn-20261212t052744z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-12 05:25](checks/2026-12.md#sk-slov-lex-op-20261212t052520z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-12 05:16](checks/2026-12.md#sk-slov-lex-zz-20261212t051643z) | slov-lex-zz | 479 | 1 | 0 | 0 | 150 (0) | kontrola zlyhala | — |
| [2026-12-11 15:14](checks/2026-12.md#sk-banskabystrica-vzn-20261211t151416z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 15:13](checks/2026-12.md#sk-zilina-vzn-20261211t151313z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 15:04](checks/2026-12.md#sk-slov-lex-zz-20261211t150436z) | slov-lex-zz | 479 | 0 | 0 | 0 | 149 (0) | kontrola zlyhala | — |
| [2026-12-11 14:14](checks/2026-12.md#sk-banskabystrica-vzn-20261211t141424z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 14:13](checks/2026-12.md#sk-zilina-vzn-20261211t141321z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 14:04](checks/2026-12.md#sk-slov-lex-zz-20261211t140437z) | slov-lex-zz | 479 | 0 | 0 | 0 | 149 (0) | kontrola zlyhala | — |
| [2026-12-11 13:14](checks/2026-12.md#sk-banskabystrica-vzn-20261211t131436z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 13:13](checks/2026-12.md#sk-zilina-vzn-20261211t131330z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 13:04](checks/2026-12.md#sk-slov-lex-zz-20261211t130446z) | slov-lex-zz | 479 | 0 | 0 | 0 | 149 (0) | kontrola zlyhala | — |
| [2026-12-11 12:14](checks/2026-12.md#sk-banskabystrica-vzn-20261211t121449z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 12:13](checks/2026-12.md#sk-zilina-vzn-20261211t121344z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 12:04](checks/2026-12.md#sk-slov-lex-zz-20261211t120447z) | slov-lex-zz | 479 | 0 | 0 | 0 | 149 (0) | kontrola zlyhala | — |
| [2026-12-11 11:29](checks/2026-12.md#sk-banskabystrica-vzn-20261211t112925z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 11:28](checks/2026-12.md#sk-zilina-vzn-20261211t112821z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 11:19](checks/2026-12.md#sk-slov-lex-zz-20261211t111936z) | slov-lex-zz | 479 | 0 | 0 | 0 | 149 (0) | kontrola zlyhala | — |
| [2026-12-11 10:14](checks/2026-12.md#sk-banskabystrica-vzn-20261211t101418z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 10:13](checks/2026-12.md#sk-zilina-vzn-20261211t101314z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 10:04](checks/2026-12.md#sk-slov-lex-zz-20261211t100442z) | slov-lex-zz | 479 | 0 | 0 | 0 | 149 (0) | kontrola zlyhala | — |
| [2026-12-11 09:14](checks/2026-12.md#sk-banskabystrica-vzn-20261211t091420z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 09:13](checks/2026-12.md#sk-zilina-vzn-20261211t091315z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 09:04](checks/2026-12.md#sk-slov-lex-zz-20261211t090445z) | slov-lex-zz | 479 | 0 | 0 | 0 | 149 (0) | kontrola zlyhala | — |
| [2026-12-11 05:29](checks/2026-12.md#sk-nitra-vzn-20261211t052943z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-11 05:29](checks/2026-12.md#sk-banskabystrica-vzn-20261211t052928z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 05:28](checks/2026-12.md#sk-zilina-vzn-20261211t052822z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-11 05:27](checks/2026-12.md#sk-bratislava-vzn-20261211t052753z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-11 05:25](checks/2026-12.md#sk-slov-lex-op-20261211t052529z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-11 05:16](checks/2026-12.md#sk-slov-lex-zz-20261211t051641z) | slov-lex-zz | 479 | 0 | 0 | 0 | 149 (0) | kontrola zlyhala | — |
| [2026-12-10 15:04](checks/2026-12.md#sk-slov-lex-zz-20261210t150441z) | slov-lex-zz | 473 | 0 | 0 | 0 | 146 (0) | kontrola zlyhala | — |
| [2026-12-10 14:04](checks/2026-12.md#sk-slov-lex-zz-20261210t140445z) | slov-lex-zz | 473 | 0 | 0 | 0 | 146 (0) | kontrola zlyhala | — |
| [2026-12-10 13:04](checks/2026-12.md#sk-slov-lex-zz-20261210t130450z) | slov-lex-zz | 473 | 0 | 0 | 0 | 146 (0) | kontrola zlyhala | — |
| [2026-12-10 12:05](checks/2026-12.md#sk-slov-lex-zz-20261210t120530z) | slov-lex-zz | 473 | 0 | 0 | 0 | 146 (0) | kontrola zlyhala | — |
| [2026-12-10 11:14](checks/2026-12.md#sk-banskabystrica-vzn-20261210t111436z) | banskabystrica-vzn | 12 | 0 | 0 | 0 | 152 (0) | bez zmeny `publish-lag` | — |
| [2026-12-10 11:13](checks/2026-12.md#sk-zilina-vzn-20261210t111357z) | zilina-vzn | 28 | 0 | 0 | 0 | 154 (0) | bez zmeny `publish-lag` | — |
| [2026-12-10 11:03](checks/2026-12.md#sk-slov-lex-zz-20261210t110355z) | slov-lex-zz | 473 | 0 | 0 | 0 | 146 (0) | kontrola zlyhala | — |
| [2026-12-10 09:30](checks/2026-12.md#sk-banskabystrica-vzn-20261210t093020z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-10 09:29](checks/2026-12.md#sk-zilina-vzn-20261210t092914z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-10 09:20](checks/2026-12.md#sk-slov-lex-zz-20261210t092026z) | slov-lex-zz | 473 | 0 | 0 | 0 | 146 (0) | kontrola zlyhala | — |
| [2026-12-10 08:15](checks/2026-12.md#sk-banskabystrica-vzn-20261210t081554z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-10 08:14](checks/2026-12.md#sk-zilina-vzn-20261210t081411z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-10 08:04](checks/2026-12.md#sk-slov-lex-zz-20261210t080436z) | slov-lex-zz | 473 | 0 | 0 | 0 | 146 (0) | kontrola zlyhala | — |
| [2026-12-10 05:22](checks/2026-12.md#sk-banskabystrica-vzn-20261210t052214z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-10 05:21](checks/2026-12.md#sk-zilina-vzn-20261210t052107z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-10 05:12](checks/2026-12.md#sk-slov-lex-zz-20261210t051237z) | slov-lex-zz | 473 | 0 | 0 | 0 | 146 (0) | kontrola zlyhala | — |
| [2026-12-10 00:15](checks/2026-12.md#sk-nitra-vzn-20261210t001526z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-10 00:15](checks/2026-12.md#sk-banskabystrica-vzn-20261210t001512z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-10 00:14](checks/2026-12.md#sk-zilina-vzn-20261210t001403z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-10 00:13](checks/2026-12.md#sk-bratislava-vzn-20261210t001326z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-10 00:10](checks/2026-12.md#sk-slov-lex-op-20261210t001059z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-10 00:00](checks/2026-12.md#sk-slov-lex-zz-20261210t000059z) | slov-lex-zz | 473 | 1 | 0 | 0 | 146 (0) | kontrola zlyhala | — |
| [2026-12-09 23:10](checks/2026-12.md#sk-banskabystrica-vzn-20261209t231011z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 23:09](checks/2026-12.md#sk-zilina-vzn-20261209t230903z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 23:00](checks/2026-12.md#sk-slov-lex-zz-20261209t230032z) | slov-lex-zz | 473 | 0 | 0 | 0 | 145 (0) | kontrola zlyhala | — |
| [2026-12-09 22:10](checks/2026-12.md#sk-banskabystrica-vzn-20261209t221009z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 22:09](checks/2026-12.md#sk-zilina-vzn-20261209t220903z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 22:00](checks/2026-12.md#sk-slov-lex-zz-20261209t220037z) | slov-lex-zz | 473 | 0 | 0 | 0 | 145 (0) | kontrola zlyhala | — |
| [2026-12-09 21:09](checks/2026-12.md#sk-banskabystrica-vzn-20261209t210955z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 21:08](checks/2026-12.md#sk-zilina-vzn-20261209t210849z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 21:00](checks/2026-12.md#sk-slov-lex-zz-20261209t210027z) | slov-lex-zz | 473 | 0 | 0 | 0 | 145 (0) | kontrola zlyhala | — |
| [2026-12-09 20:10](checks/2026-12.md#sk-banskabystrica-vzn-20261209t201024z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 20:09](checks/2026-12.md#sk-zilina-vzn-20261209t200914z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 20:00](checks/2026-12.md#sk-slov-lex-zz-20261209t200041z) | slov-lex-zz | 473 | 0 | 0 | 0 | 145 (0) | kontrola zlyhala | — |
| [2026-12-09 19:11](checks/2026-12.md#sk-banskabystrica-vzn-20261209t191151z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 19:10](checks/2026-12.md#sk-zilina-vzn-20261209t191046z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 18:59](checks/2026-12.md#sk-slov-lex-zz-20261209t185947z) | slov-lex-zz | 478 | 0 | 0 | 0 | 145 (0) | kontrola zlyhala | — |
| [2026-12-09 18:09](checks/2026-12.md#sk-banskabystrica-vzn-20261209t180957z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 18:08](checks/2026-12.md#sk-zilina-vzn-20261209t180849z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 18:00](checks/2026-12.md#sk-slov-lex-zz-20261209t180031z) | slov-lex-zz | 473 | 0 | 0 | 0 | 145 (0) | kontrola zlyhala | — |
| [2026-12-09 15:32](checks/2026-12.md#sk-nitra-vzn-20261209t153235z) | nitra-vzn | 128 | 0 | 1 | 0 | 3 (0) | našli sa zmeny | — |
| [2026-12-09 15:32](checks/2026-12.md#sk-banskabystrica-vzn-20261209t153218z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 15:31](checks/2026-12.md#sk-zilina-vzn-20261209t153102z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-09 15:30](checks/2026-12.md#sk-bratislava-vzn-20261209t153029z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-09 15:27](checks/2026-12.md#sk-slov-lex-op-20261209t152757z) | slov-lex-op | 144 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-09 15:18](checks/2026-12.md#sk-slov-lex-zz-20261209t151807z) | slov-lex-zz | 474 | 2 | 4 | 1 | 145 (0) | kontrola zlyhala | — |
| [2026-12-08 16:04](checks/2026-12.md#sk-banskabystrica-vzn-20261208t160438z) | banskabystrica-vzn | 0 | 0 | 0 | 0 | 0 (0) | kontrola zlyhala | — |
| [2026-12-08 16:04](checks/2026-12.md#sk-zilina-vzn-20261208t160438z) | zilina-vzn | 0 | 0 | 0 | 0 | 0 (0) | kontrola zlyhala | — |
| [2026-12-08 16:04](checks/2026-12.md#sk-slov-lex-zz-20261208t160438z) | slov-lex-zz | 0 | 0 | 0 | 0 | 0 (0) | kontrola zlyhala | — |
| [2026-12-08 15:23](checks/2026-12.md#sk-banskabystrica-vzn-20261208t152337z) | banskabystrica-vzn | 0 | 0 | 0 | 0 | 0 (0) | kontrola zlyhala | — |
| [2026-12-08 15:23](checks/2026-12.md#sk-zilina-vzn-20261208t152337z) | zilina-vzn | 0 | 0 | 0 | 0 | 0 (0) | kontrola zlyhala | — |
| [2026-12-08 09:10](checks/2026-12.md#sk-slov-lex-zz-20261208t091036z) | slov-lex-zz | 460 | 0 | 0 | 0 | 141 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-08 08:17](checks/2026-12.md#sk-banskabystrica-vzn-20261208t081714z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-08 08:16](checks/2026-12.md#sk-zilina-vzn-20261208t081605z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-08 08:04](checks/2026-12.md#sk-slov-lex-zz-20261208t080440z) | slov-lex-zz | 471 | 0 | 0 | 0 | 141 (0) | kontrola zlyhala | — |
| [2026-12-08 05:37](checks/2026-12.md#sk-nitra-vzn-20261208t053723z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-08 05:37](checks/2026-12.md#sk-banskabystrica-vzn-20261208t053704z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-08 05:34](checks/2026-12.md#sk-zilina-vzn-20261208t053445z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-08 05:34](checks/2026-12.md#sk-bratislava-vzn-20261208t053413z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-08 05:30](checks/2026-12.md#sk-slov-lex-op-20261208t053040z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny `verify-differ` | — |
| [2026-12-08 05:20](checks/2026-12.md#sk-slov-lex-zz-20261208t052056z) | slov-lex-zz | 469 | 2 | 0 | 0 | 141 (0) | kontrola zlyhala | — |
| [2026-12-07 15:29](checks/2026-12.md#sk-banskabystrica-vzn-20261207t152923z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 15:20](checks/2026-12.md#sk-zilina-vzn-20261207t152032z) | zilina-vzn | 28 | 0 | 0 | 0 | 154 (0) | bez zmeny `publish-lag` | — |
| [2026-12-07 15:05](checks/2026-12.md#sk-slov-lex-zz-20261207t150510z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-07 14:19](checks/2026-12.md#sk-banskabystrica-vzn-20261207t141952z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 14:18](checks/2026-12.md#sk-zilina-vzn-20261207t141825z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 14:04](checks/2026-12.md#sk-slov-lex-zz-20261207t140439z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-07 12:29](checks/2026-12.md#sk-banskabystrica-vzn-20261207t122928z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 12:28](checks/2026-12.md#sk-zilina-vzn-20261207t122818z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 12:17](checks/2026-12.md#sk-slov-lex-zz-20261207t121711z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-07 11:14](checks/2026-12.md#sk-banskabystrica-vzn-20261207t111432z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 11:13](checks/2026-12.md#sk-zilina-vzn-20261207t111324z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 11:04](checks/2026-12.md#sk-slov-lex-zz-20261207t110458z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-07 10:31](checks/2026-12.md#sk-banskabystrica-vzn-20261207t103108z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 10:30](checks/2026-12.md#sk-zilina-vzn-20261207t103002z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 10:21](checks/2026-12.md#sk-slov-lex-zz-20261207t102134z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-07 09:14](checks/2026-12.md#sk-banskabystrica-vzn-20261207t091420z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 09:13](checks/2026-12.md#sk-zilina-vzn-20261207t091310z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 09:04](checks/2026-12.md#sk-slov-lex-zz-20261207t090440z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-07 08:14](checks/2026-12.md#sk-banskabystrica-vzn-20261207t081405z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 08:12](checks/2026-12.md#sk-zilina-vzn-20261207t081259z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 08:04](checks/2026-12.md#sk-slov-lex-zz-20261207t080436z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-07 05:34](checks/2026-12.md#sk-nitra-vzn-20261207t053459z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-07 05:34](checks/2026-12.md#sk-banskabystrica-vzn-20261207t053442z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 05:33](checks/2026-12.md#sk-zilina-vzn-20261207t053335z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-07 05:33](checks/2026-12.md#sk-bratislava-vzn-20261207t053302z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-07 05:29](checks/2026-12.md#sk-slov-lex-op-20261207t052947z) | slov-lex-op | 144 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-07 05:21](checks/2026-12.md#sk-slov-lex-zz-20261207t052123z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-06 16:14](checks/2026-12.md#sk-banskabystrica-vzn-20261206t161417z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 16:13](checks/2026-12.md#sk-zilina-vzn-20261206t161306z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 16:04](checks/2026-12.md#sk-slov-lex-zz-20261206t160440z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-06 15:17](checks/2026-12.md#sk-banskabystrica-vzn-20261206t151705z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 15:15](checks/2026-12.md#sk-zilina-vzn-20261206t151556z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 15:06](checks/2026-12.md#sk-slov-lex-zz-20261206t150654z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-06 14:14](checks/2026-12.md#sk-banskabystrica-vzn-20261206t141440z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 14:13](checks/2026-12.md#sk-zilina-vzn-20261206t141325z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 14:04](checks/2026-12.md#sk-slov-lex-zz-20261206t140449z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-06 13:39](checks/2026-12.md#sk-banskabystrica-vzn-20261206t133913z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 13:38](checks/2026-12.md#sk-zilina-vzn-20261206t133801z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 13:29](checks/2026-12.md#sk-slov-lex-zz-20261206t132936z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-06 11:14](checks/2026-12.md#sk-banskabystrica-vzn-20261206t111411z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 11:13](checks/2026-12.md#sk-zilina-vzn-20261206t111303z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 11:04](checks/2026-12.md#sk-slov-lex-zz-20261206t110443z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-06 10:14](checks/2026-12.md#sk-banskabystrica-vzn-20261206t101408z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 10:13](checks/2026-12.md#sk-zilina-vzn-20261206t101302z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 10:04](checks/2026-12.md#sk-slov-lex-zz-20261206t100439z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-06 09:14](checks/2026-12.md#sk-banskabystrica-vzn-20261206t091410z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 09:13](checks/2026-12.md#sk-zilina-vzn-20261206t091305z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 09:04](checks/2026-12.md#sk-slov-lex-zz-20261206t090440z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-06 05:45](checks/2026-12.md#sk-nitra-vzn-20261206t054550z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-06 05:45](checks/2026-12.md#sk-banskabystrica-vzn-20261206t054533z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 05:44](checks/2026-12.md#sk-zilina-vzn-20261206t054425z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-06 05:43](checks/2026-12.md#sk-bratislava-vzn-20261206t054350z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-06 05:40](checks/2026-12.md#sk-slov-lex-op-20261206t054015z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny `verify-differ` | — |
| [2026-12-06 05:31](checks/2026-12.md#sk-slov-lex-zz-20261206t053118z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-05 15:13](checks/2026-12.md#sk-banskabystrica-vzn-20261205t151358z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 15:12](checks/2026-12.md#sk-zilina-vzn-20261205t151254z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 15:04](checks/2026-12.md#sk-slov-lex-zz-20261205t150437z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-05 14:14](checks/2026-12.md#sk-banskabystrica-vzn-20261205t141409z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 14:12](checks/2026-12.md#sk-zilina-vzn-20261205t141257z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 14:04](checks/2026-12.md#sk-slov-lex-zz-20261205t140438z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-05 13:14](checks/2026-12.md#sk-banskabystrica-vzn-20261205t131404z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 13:12](checks/2026-12.md#sk-zilina-vzn-20261205t131258z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 13:04](checks/2026-12.md#sk-slov-lex-zz-20261205t130442z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-05 12:17](checks/2026-12.md#sk-banskabystrica-vzn-20261205t121716z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 12:16](checks/2026-12.md#sk-zilina-vzn-20261205t121604z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 12:05](checks/2026-12.md#sk-slov-lex-zz-20261205t120502z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-05 11:21](checks/2026-12.md#sk-banskabystrica-vzn-20261205t112111z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 11:19](checks/2026-12.md#sk-zilina-vzn-20261205t111956z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 11:05](checks/2026-12.md#sk-slov-lex-zz-20261205t110553z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-05 10:14](checks/2026-12.md#sk-banskabystrica-vzn-20261205t101407z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 10:13](checks/2026-12.md#sk-zilina-vzn-20261205t101301z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 10:04](checks/2026-12.md#sk-slov-lex-zz-20261205t100439z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-05 09:14](checks/2026-12.md#sk-banskabystrica-vzn-20261205t091401z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 09:12](checks/2026-12.md#sk-zilina-vzn-20261205t091256z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 09:04](checks/2026-12.md#sk-slov-lex-zz-20261205t090439z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-05 08:14](checks/2026-12.md#sk-banskabystrica-vzn-20261205t081415z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 08:13](checks/2026-12.md#sk-zilina-vzn-20261205t081309z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 08:04](checks/2026-12.md#sk-slov-lex-zz-20261205t080440z) | slov-lex-zz | 465 | 0 | 0 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-05 05:37](checks/2026-12.md#sk-nitra-vzn-20261205t053753z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-05 05:37](checks/2026-12.md#sk-banskabystrica-vzn-20261205t053737z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 05:36](checks/2026-12.md#sk-zilina-vzn-20261205t053630z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-05 05:35](checks/2026-12.md#sk-bratislava-vzn-20261205t053549z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-05 05:32](checks/2026-12.md#sk-slov-lex-op-20261205t053258z) | slov-lex-op | 142 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-05 05:24](checks/2026-12.md#sk-slov-lex-zz-20261205t052427z) | slov-lex-zz | 465 | 0 | 3 | 0 | 139 (0) | kontrola zlyhala | — |
| [2026-12-04 15:16](checks/2026-12.md#sk-banskabystrica-vzn-20261204t151654z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 15:15](checks/2026-12.md#sk-zilina-vzn-20261204t151531z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 15:05](checks/2026-12.md#sk-slov-lex-zz-20261204t150527z) | slov-lex-zz | 459 | 0 | 0 | 0 | 136 (0) | kontrola zlyhala | — |
| [2026-12-04 14:13](checks/2026-12.md#sk-banskabystrica-vzn-20261204t141358z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 14:12](checks/2026-12.md#sk-zilina-vzn-20261204t141249z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 14:04](checks/2026-12.md#sk-slov-lex-zz-20261204t140438z) | slov-lex-zz | 459 | 0 | 0 | 0 | 136 (0) | kontrola zlyhala | — |
| [2026-12-04 13:14](checks/2026-12.md#sk-banskabystrica-vzn-20261204t131401z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 13:12](checks/2026-12.md#sk-zilina-vzn-20261204t131257z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 13:04](checks/2026-12.md#sk-slov-lex-zz-20261204t130444z) | slov-lex-zz | 459 | 0 | 0 | 0 | 136 (0) | kontrola zlyhala | — |
| [2026-12-04 12:13](checks/2026-12.md#sk-banskabystrica-vzn-20261204t121358z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 12:12](checks/2026-12.md#sk-zilina-vzn-20261204t121254z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 12:04](checks/2026-12.md#sk-slov-lex-zz-20261204t120440z) | slov-lex-zz | 459 | 0 | 0 | 0 | 136 (0) | kontrola zlyhala | — |
| [2026-12-04 11:14](checks/2026-12.md#sk-banskabystrica-vzn-20261204t111411z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 11:13](checks/2026-12.md#sk-zilina-vzn-20261204t111305z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 11:04](checks/2026-12.md#sk-slov-lex-zz-20261204t110444z) | slov-lex-zz | 459 | 0 | 0 | 0 | 136 (0) | kontrola zlyhala | — |
| [2026-12-04 10:14](checks/2026-12.md#sk-banskabystrica-vzn-20261204t101445z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 10:13](checks/2026-12.md#sk-zilina-vzn-20261204t101341z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 10:05](checks/2026-12.md#sk-slov-lex-zz-20261204t100527z) | slov-lex-zz | 459 | 0 | 0 | 0 | 136 (0) | kontrola zlyhala | — |
| [2026-12-04 09:13](checks/2026-12.md#sk-banskabystrica-vzn-20261204t091350z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 09:12](checks/2026-12.md#sk-zilina-vzn-20261204t091245z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 09:04](checks/2026-12.md#sk-slov-lex-zz-20261204t090439z) | slov-lex-zz | 459 | 0 | 0 | 0 | 136 (0) | kontrola zlyhala | — |
| [2026-12-04 08:14](checks/2026-12.md#sk-banskabystrica-vzn-20261204t081410z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 08:13](checks/2026-12.md#sk-zilina-vzn-20261204t081304z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 08:04](checks/2026-12.md#sk-slov-lex-zz-20261204t080438z) | slov-lex-zz | 459 | 0 | 1 | 0 | 136 (0) | kontrola zlyhala | — |
| [2026-12-04 05:33](checks/2026-12.md#sk-nitra-vzn-20261204t053359z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-04 05:33](checks/2026-12.md#sk-banskabystrica-vzn-20261204t053341z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 05:32](checks/2026-12.md#sk-zilina-vzn-20261204t053216z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-04 05:31](checks/2026-12.md#sk-bratislava-vzn-20261204t053145z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-04 05:28](checks/2026-12.md#sk-slov-lex-op-20261204t052834z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-04 05:20](checks/2026-12.md#sk-slov-lex-zz-20261204t052023z) | slov-lex-zz | 459 | 2 | 1 | 0 | 136 (0) | kontrola zlyhala | — |
| [2026-12-03 15:13](checks/2026-12.md#sk-banskabystrica-vzn-20261203t151356z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 15:12](checks/2026-12.md#sk-zilina-vzn-20261203t151249z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 15:04](checks/2026-12.md#sk-slov-lex-zz-20261203t150440z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-03 14:14](checks/2026-12.md#sk-banskabystrica-vzn-20261203t141404z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 14:12](checks/2026-12.md#sk-zilina-vzn-20261203t141251z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 14:04](checks/2026-12.md#sk-slov-lex-zz-20261203t140438z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-03 13:14](checks/2026-12.md#sk-banskabystrica-vzn-20261203t131412z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 13:13](checks/2026-12.md#sk-zilina-vzn-20261203t131306z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 13:04](checks/2026-12.md#sk-slov-lex-zz-20261203t130449z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-03 12:13](checks/2026-12.md#sk-banskabystrica-vzn-20261203t121344z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 12:12](checks/2026-12.md#sk-zilina-vzn-20261203t121239z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 12:04](checks/2026-12.md#sk-slov-lex-zz-20261203t120435z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-03 11:13](checks/2026-12.md#sk-banskabystrica-vzn-20261203t111351z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 11:12](checks/2026-12.md#sk-zilina-vzn-20261203t111245z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 11:04](checks/2026-12.md#sk-slov-lex-zz-20261203t110437z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-03 10:14](checks/2026-12.md#sk-banskabystrica-vzn-20261203t101405z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 10:12](checks/2026-12.md#sk-zilina-vzn-20261203t101250z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 10:04](checks/2026-12.md#sk-slov-lex-zz-20261203t100442z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-03 09:13](checks/2026-12.md#sk-banskabystrica-vzn-20261203t091354z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 09:12](checks/2026-12.md#sk-zilina-vzn-20261203t091248z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 09:04](checks/2026-12.md#sk-slov-lex-zz-20261203t090437z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-03 08:13](checks/2026-12.md#sk-banskabystrica-vzn-20261203t081353z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 08:12](checks/2026-12.md#sk-zilina-vzn-20261203t081244z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 08:04](checks/2026-12.md#sk-slov-lex-zz-20261203t080439z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-03 05:33](checks/2026-12.md#sk-nitra-vzn-20261203t053310z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-03 05:32](checks/2026-12.md#sk-banskabystrica-vzn-20261203t053253z) | banskabystrica-vzn | 17 | 0 | 1 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 05:31](checks/2026-12.md#sk-zilina-vzn-20261203t053135z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-03 05:31](checks/2026-12.md#sk-bratislava-vzn-20261203t053104z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-03 05:28](checks/2026-12.md#sk-slov-lex-op-20261203t052831z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-03 05:20](checks/2026-12.md#sk-slov-lex-zz-20261203t052023z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-02 15:14](checks/2026-12.md#sk-banskabystrica-vzn-20261202t151406z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 15:13](checks/2026-12.md#sk-zilina-vzn-20261202t151302z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 15:04](checks/2026-12.md#sk-slov-lex-zz-20261202t150436z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-02 14:13](checks/2026-12.md#sk-banskabystrica-vzn-20261202t141355z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 14:12](checks/2026-12.md#sk-zilina-vzn-20261202t141247z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 14:04](checks/2026-12.md#sk-slov-lex-zz-20261202t140436z) | slov-lex-zz | 455 | 0 | 0 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-02 13:14](checks/2026-12.md#sk-banskabystrica-vzn-20261202t131404z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 13:13](checks/2026-12.md#sk-zilina-vzn-20261202t131300z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 13:04](checks/2026-12.md#sk-slov-lex-zz-20261202t130445z) | slov-lex-zz | 455 | 0 | 5 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-02 12:14](checks/2026-12.md#sk-banskabystrica-vzn-20261202t121408z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 12:13](checks/2026-12.md#sk-zilina-vzn-20261202t121304z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 12:04](checks/2026-12.md#sk-slov-lex-zz-20261202t120437z) | slov-lex-zz | 455 | 0 | 7 | 0 | 133 (0) | kontrola zlyhala | — |
| [2026-12-02 11:14](checks/2026-12.md#sk-banskabystrica-vzn-20261202t111412z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 11:13](checks/2026-12.md#sk-zilina-vzn-20261202t111304z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 11:04](checks/2026-12.md#sk-slov-lex-zz-20261202t110456z) | slov-lex-zz | 445 | 0 | 0 | 0 | 129 (0) | kontrola zlyhala | — |
| [2026-12-02 10:13](checks/2026-12.md#sk-banskabystrica-vzn-20261202t101347z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 10:12](checks/2026-12.md#sk-zilina-vzn-20261202t101238z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 10:04](checks/2026-12.md#sk-slov-lex-zz-20261202t100439z) | slov-lex-zz | 445 | 0 | 0 | 0 | 129 (0) | kontrola zlyhala | — |
| [2026-12-02 09:13](checks/2026-12.md#sk-banskabystrica-vzn-20261202t091348z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 09:12](checks/2026-12.md#sk-zilina-vzn-20261202t091241z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 09:04](checks/2026-12.md#sk-slov-lex-zz-20261202t090442z) | slov-lex-zz | 445 | 0 | 0 | 0 | 129 (0) | kontrola zlyhala | — |
| [2026-12-02 08:13](checks/2026-12.md#sk-banskabystrica-vzn-20261202t081343z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 08:12](checks/2026-12.md#sk-zilina-vzn-20261202t081236z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 08:04](checks/2026-12.md#sk-slov-lex-zz-20261202t080437z) | slov-lex-zz | 445 | 0 | 0 | 0 | 129 (0) | kontrola zlyhala | — |
| [2026-12-02 05:34](checks/2026-12.md#sk-nitra-vzn-20261202t053416z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-02 05:33](checks/2026-12.md#sk-banskabystrica-vzn-20261202t053359z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 05:32](checks/2026-12.md#sk-zilina-vzn-20261202t053240z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-02 05:32](checks/2026-12.md#sk-bratislava-vzn-20261202t053208z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-02 05:28](checks/2026-12.md#sk-slov-lex-op-20261202t052843z) | slov-lex-op | 144 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-12-02 05:20](checks/2026-12.md#sk-slov-lex-zz-20261202t052036z) | slov-lex-zz | 445 | 8 | 2 | 0 | 129 (0) | kontrola zlyhala | — |
| [2026-12-01 15:13](checks/2026-12.md#sk-banskabystrica-vzn-20261201t151333z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 15:12](checks/2026-12.md#sk-zilina-vzn-20261201t151229z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 15:04](checks/2026-12.md#sk-slov-lex-zz-20261201t150436z) | slov-lex-zz | 437 | 0 | 0 | 0 | 119 (0) | kontrola zlyhala | — |
| [2026-12-01 14:13](checks/2026-12.md#sk-banskabystrica-vzn-20261201t141326z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 14:12](checks/2026-12.md#sk-zilina-vzn-20261201t141223z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 14:04](checks/2026-12.md#sk-slov-lex-zz-20261201t140435z) | slov-lex-zz | 437 | 0 | 0 | 0 | 119 (0) | kontrola zlyhala | — |
| [2026-12-01 13:13](checks/2026-12.md#sk-banskabystrica-vzn-20261201t131352z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 13:12](checks/2026-12.md#sk-zilina-vzn-20261201t131248z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 13:04](checks/2026-12.md#sk-slov-lex-zz-20261201t130443z) | slov-lex-zz | 437 | 0 | 0 | 0 | 119 (0) | kontrola zlyhala | — |
| [2026-12-01 12:13](checks/2026-12.md#sk-banskabystrica-vzn-20261201t121340z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 12:12](checks/2026-12.md#sk-zilina-vzn-20261201t121236z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 12:04](checks/2026-12.md#sk-slov-lex-zz-20261201t120443z) | slov-lex-zz | 437 | 0 | 0 | 0 | 119 (0) | kontrola zlyhala | — |
| [2026-12-01 11:15](checks/2026-12.md#sk-banskabystrica-vzn-20261201t111527z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 11:14](checks/2026-12.md#sk-zilina-vzn-20261201t111421z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 11:04](checks/2026-12.md#sk-slov-lex-zz-20261201t110440z) | slov-lex-zz | 437 | 0 | 0 | 0 | 119 (0) | kontrola zlyhala | — |
| [2026-12-01 09:13](checks/2026-12.md#sk-banskabystrica-vzn-20261201t091332z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 09:12](checks/2026-12.md#sk-zilina-vzn-20261201t091225z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 09:04](checks/2026-12.md#sk-slov-lex-zz-20261201t090438z) | slov-lex-zz | 437 | 0 | 0 | 0 | 119 (0) | kontrola zlyhala | — |
| [2026-12-01 08:13](checks/2026-12.md#sk-banskabystrica-vzn-20261201t081342z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 08:12](checks/2026-12.md#sk-zilina-vzn-20261201t081232z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 08:04](checks/2026-12.md#sk-slov-lex-zz-20261201t080438z) | slov-lex-zz | 437 | 0 | 1 | 0 | 119 (0) | kontrola zlyhala | — |
| [2026-12-01 05:34](checks/2026-12.md#sk-nitra-vzn-20261201t053416z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-12-01 05:33](checks/2026-12.md#sk-banskabystrica-vzn-20261201t053359z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 05:32](checks/2026-12.md#sk-zilina-vzn-20261201t053247z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-12-01 05:32](checks/2026-12.md#sk-bratislava-vzn-20261201t053210z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-12-01 05:29](checks/2026-12.md#sk-slov-lex-op-20261201t052929z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny `verify-differ` | — |
| [2026-12-01 05:21](checks/2026-12.md#sk-slov-lex-zz-20261201t052136z) | slov-lex-zz | 437 | 1 | 12 | 0 | 119 (0) | kontrola zlyhala | — |
| [2026-11-30 15:12](checks/2026-11.md#sk-banskabystrica-vzn-20261130t151255z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 15:11](checks/2026-11.md#sk-zilina-vzn-20261130t151148z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 15:04](checks/2026-11.md#sk-slov-lex-zz-20261130t150436z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-30 14:20](checks/2026-11.md#sk-banskabystrica-vzn-20261130t142011z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 14:18](checks/2026-11.md#sk-zilina-vzn-20261130t141849z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 14:04](checks/2026-11.md#sk-slov-lex-zz-20261130t140449z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-30 13:12](checks/2026-11.md#sk-banskabystrica-vzn-20261130t131257z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 13:11](checks/2026-11.md#sk-zilina-vzn-20261130t131151z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 13:04](checks/2026-11.md#sk-slov-lex-zz-20261130t130444z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-30 12:15](checks/2026-11.md#sk-banskabystrica-vzn-20261130t121515z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 12:13](checks/2026-11.md#sk-zilina-vzn-20261130t121352z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 12:04](checks/2026-11.md#sk-slov-lex-zz-20261130t120453z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-30 11:14](checks/2026-11.md#sk-banskabystrica-vzn-20261130t111403z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 11:12](checks/2026-11.md#sk-zilina-vzn-20261130t111247z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 11:05](checks/2026-11.md#sk-slov-lex-zz-20261130t110500z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-30 10:12](checks/2026-11.md#sk-banskabystrica-vzn-20261130t101249z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 10:11](checks/2026-11.md#sk-zilina-vzn-20261130t101144z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 10:04](checks/2026-11.md#sk-slov-lex-zz-20261130t100449z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-30 09:12](checks/2026-11.md#sk-banskabystrica-vzn-20261130t091234z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 09:11](checks/2026-11.md#sk-zilina-vzn-20261130t091127z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 09:04](checks/2026-11.md#sk-slov-lex-zz-20261130t090436z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-30 08:12](checks/2026-11.md#sk-banskabystrica-vzn-20261130t081233z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 08:11](checks/2026-11.md#sk-zilina-vzn-20261130t081128z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 08:04](checks/2026-11.md#sk-slov-lex-zz-20261130t080436z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-30 05:35](checks/2026-11.md#sk-nitra-vzn-20261130t053517z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-11-30 05:35](checks/2026-11.md#sk-banskabystrica-vzn-20261130t053501z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 05:33](checks/2026-11.md#sk-zilina-vzn-20261130t053351z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-30 05:33](checks/2026-11.md#sk-bratislava-vzn-20261130t053317z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-11-30 05:29](checks/2026-11.md#sk-slov-lex-op-20261130t052943z) | slov-lex-op | 144 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-11-30 05:22](checks/2026-11.md#sk-slov-lex-zz-20261130t052247z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-29 16:13](checks/2026-11.md#sk-banskabystrica-vzn-20261129t161309z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 16:11](checks/2026-11.md#sk-zilina-vzn-20261129t161153z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 16:04](checks/2026-11.md#sk-slov-lex-zz-20261129t160444z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-29 15:12](checks/2026-11.md#sk-banskabystrica-vzn-20261129t151252z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 15:11](checks/2026-11.md#sk-zilina-vzn-20261129t151139z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 15:04](checks/2026-11.md#sk-slov-lex-zz-20261129t150438z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-29 14:13](checks/2026-11.md#sk-banskabystrica-vzn-20261129t141303z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 14:11](checks/2026-11.md#sk-zilina-vzn-20261129t141147z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 14:04](checks/2026-11.md#sk-slov-lex-zz-20261129t140443z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-29 12:53](checks/2026-11.md#sk-banskabystrica-vzn-20261129t125337z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 12:52](checks/2026-11.md#sk-zilina-vzn-20261129t125220z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 12:45](checks/2026-11.md#sk-slov-lex-zz-20261129t124521z) | slov-lex-zz | 382 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-29 10:12](checks/2026-11.md#sk-banskabystrica-vzn-20261129t101238z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 10:11](checks/2026-11.md#sk-zilina-vzn-20261129t101132z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 10:04](checks/2026-11.md#sk-slov-lex-zz-20261129t100435z) | slov-lex-zz | 384 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-29 09:12](checks/2026-11.md#sk-banskabystrica-vzn-20261129t091240z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 09:11](checks/2026-11.md#sk-zilina-vzn-20261129t091135z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 09:04](checks/2026-11.md#sk-slov-lex-zz-20261129t090436z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-29 08:13](checks/2026-11.md#sk-banskabystrica-vzn-20261129t081323z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 08:12](checks/2026-11.md#sk-zilina-vzn-20261129t081216z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 08:05](checks/2026-11.md#sk-slov-lex-zz-20261129t080515z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-29 05:23](checks/2026-11.md#sk-nitra-vzn-20261129t052349z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-11-29 05:23](checks/2026-11.md#sk-banskabystrica-vzn-20261129t052333z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 05:22](checks/2026-11.md#sk-zilina-vzn-20261129t052226z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-29 05:21](checks/2026-11.md#sk-bratislava-vzn-20261129t052156z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-11-29 05:19](checks/2026-11.md#sk-slov-lex-op-20261129t051933z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny `verify-differ` | — |
| [2026-11-29 05:12](checks/2026-11.md#sk-slov-lex-zz-20261129t051227z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-28 16:13](checks/2026-11.md#sk-banskabystrica-vzn-20261128t161326z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 16:12](checks/2026-11.md#sk-zilina-vzn-20261128t161208z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 16:04](checks/2026-11.md#sk-slov-lex-zz-20261128t160458z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-28 15:14](checks/2026-11.md#sk-banskabystrica-vzn-20261128t151432z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 15:12](checks/2026-11.md#sk-zilina-vzn-20261128t151256z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 15:05](checks/2026-11.md#sk-slov-lex-zz-20261128t150514z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-28 14:14](checks/2026-11.md#sk-banskabystrica-vzn-20261128t141451z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 14:13](checks/2026-11.md#sk-zilina-vzn-20261128t141331z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 14:05](checks/2026-11.md#sk-slov-lex-zz-20261128t140506z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-28 10:12](checks/2026-11.md#sk-banskabystrica-vzn-20261128t101235z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 10:11](checks/2026-11.md#sk-zilina-vzn-20261128t101128z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 10:04](checks/2026-11.md#sk-slov-lex-zz-20261128t100435z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-28 09:12](checks/2026-11.md#sk-banskabystrica-vzn-20261128t091234z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 09:11](checks/2026-11.md#sk-zilina-vzn-20261128t091128z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 09:04](checks/2026-11.md#sk-slov-lex-zz-20261128t090434z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-28 08:12](checks/2026-11.md#sk-banskabystrica-vzn-20261128t081231z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 08:11](checks/2026-11.md#sk-zilina-vzn-20261128t081126z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 08:04](checks/2026-11.md#sk-slov-lex-zz-20261128t080434z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-28 07:05](checks/2026-11.md#sk-banskabystrica-vzn-20261128t070517z) | banskabystrica-vzn | 0 | 0 | 0 | 0 | 0 (0) | kontrola zlyhala | — |
| [2026-11-28 07:04](checks/2026-11.md#sk-zilina-vzn-20261128t070456z) | zilina-vzn | 0 | 0 | 0 | 0 | 0 (0) | kontrola zlyhala | — |
| [2026-11-28 07:04](checks/2026-11.md#sk-slov-lex-zz-20261128t070434z) | slov-lex-zz | 0 | 0 | 0 | 0 | 0 (0) | kontrola zlyhala | — |
| [2026-11-28 05:31](checks/2026-11.md#sk-nitra-vzn-20261128t053153z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-11-28 05:31](checks/2026-11.md#sk-banskabystrica-vzn-20261128t053138z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 05:30](checks/2026-11.md#sk-zilina-vzn-20261128t053032z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-28 05:29](checks/2026-11.md#sk-bratislava-vzn-20261128t052958z) | bratislava-vzn | 22 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-11-28 05:27](checks/2026-11.md#sk-slov-lex-op-20261128t052735z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-11-28 05:20](checks/2026-11.md#sk-slov-lex-zz-20261128t052041z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-27 15:14](checks/2026-11.md#sk-banskabystrica-vzn-20261127t151431z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 15:13](checks/2026-11.md#sk-zilina-vzn-20261127t151319z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 15:04](checks/2026-11.md#sk-slov-lex-zz-20261127t150444z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-27 14:13](checks/2026-11.md#sk-banskabystrica-vzn-20261127t141319z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 14:12](checks/2026-11.md#sk-zilina-vzn-20261127t141210z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 14:04](checks/2026-11.md#sk-slov-lex-zz-20261127t140438z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-27 13:13](checks/2026-11.md#sk-banskabystrica-vzn-20261127t131312z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 13:12](checks/2026-11.md#sk-zilina-vzn-20261127t131207z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 13:04](checks/2026-11.md#sk-slov-lex-zz-20261127t130453z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-27 12:12](checks/2026-11.md#sk-banskabystrica-vzn-20261127t121245z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 12:11](checks/2026-11.md#sk-zilina-vzn-20261127t121141z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 12:04](checks/2026-11.md#sk-slov-lex-zz-20261127t120436z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-27 11:12](checks/2026-11.md#sk-banskabystrica-vzn-20261127t111245z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 11:11](checks/2026-11.md#sk-zilina-vzn-20261127t111140z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 11:04](checks/2026-11.md#sk-slov-lex-zz-20261127t110435z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-27 10:12](checks/2026-11.md#sk-banskabystrica-vzn-20261127t101255z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 10:11](checks/2026-11.md#sk-zilina-vzn-20261127t101149z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 10:04](checks/2026-11.md#sk-slov-lex-zz-20261127t100435z) | slov-lex-zz | 387 | 0 | 1 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-27 09:12](checks/2026-11.md#sk-banskabystrica-vzn-20261127t091237z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 09:11](checks/2026-11.md#sk-zilina-vzn-20261127t091130z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 09:04](checks/2026-11.md#sk-slov-lex-zz-20261127t090435z) | slov-lex-zz | 387 | 0 | 4 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-27 08:13](checks/2026-11.md#sk-banskabystrica-vzn-20261127t081302z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 08:11](checks/2026-11.md#sk-zilina-vzn-20261127t081150z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 08:04](checks/2026-11.md#sk-slov-lex-zz-20261127t080438z) | slov-lex-zz | 387 | 0 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-27 05:33](checks/2026-11.md#sk-nitra-vzn-20261127t053343z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-11-27 05:33](checks/2026-11.md#sk-banskabystrica-vzn-20261127t053326z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 05:31](checks/2026-11.md#sk-zilina-vzn-20261127t053111z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-27 05:30](checks/2026-11.md#sk-bratislava-vzn-20261127t053039z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-11-27 05:28](checks/2026-11.md#sk-slov-lex-op-20261127t052806z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-11-27 05:20](checks/2026-11.md#sk-slov-lex-zz-20261127t052055z) | slov-lex-zz | 387 | 7 | 0 | 0 | 106 (0) | kontrola zlyhala | — |
| [2026-11-26 15:25](checks/2026-11.md#sk-banskabystrica-vzn-20261126t152513z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 15:24](checks/2026-11.md#sk-zilina-vzn-20261126t152407z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 15:14](checks/2026-11.md#sk-slov-lex-zz-20261126t151404z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-26 14:13](checks/2026-11.md#sk-banskabystrica-vzn-20261126t141332z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 14:12](checks/2026-11.md#sk-zilina-vzn-20261126t141228z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 14:04](checks/2026-11.md#sk-slov-lex-zz-20261126t140447z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-26 13:12](checks/2026-11.md#sk-banskabystrica-vzn-20261126t131254z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 13:11](checks/2026-11.md#sk-zilina-vzn-20261126t131149z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 13:04](checks/2026-11.md#sk-slov-lex-zz-20261126t130439z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-26 12:12](checks/2026-11.md#sk-banskabystrica-vzn-20261126t121249z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 12:11](checks/2026-11.md#sk-zilina-vzn-20261126t121142z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 12:04](checks/2026-11.md#sk-slov-lex-zz-20261126t120432z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-26 11:13](checks/2026-11.md#sk-banskabystrica-vzn-20261126t111316z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 11:12](checks/2026-11.md#sk-zilina-vzn-20261126t111209z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 11:04](checks/2026-11.md#sk-slov-lex-zz-20261126t110453z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-26 10:14](checks/2026-11.md#sk-banskabystrica-vzn-20261126t101416z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 10:13](checks/2026-11.md#sk-zilina-vzn-20261126t101301z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 10:05](checks/2026-11.md#sk-slov-lex-zz-20261126t100513z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-26 09:29](checks/2026-11.md#sk-banskabystrica-vzn-20261126t092913z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 09:28](checks/2026-11.md#sk-zilina-vzn-20261126t092808z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 09:20](checks/2026-11.md#sk-slov-lex-zz-20261126t092054z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-26 05:33](checks/2026-11.md#sk-nitra-vzn-20261126t053304z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-11-26 05:32](checks/2026-11.md#sk-banskabystrica-vzn-20261126t053238z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 05:30](checks/2026-11.md#sk-zilina-vzn-20261126t053055z) | zilina-vzn | 57 | 0 | 0 | 0 | 154 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-26 05:30](checks/2026-11.md#sk-bratislava-vzn-20261126t053022z) | bratislava-vzn | 21 | 0 | 0 | 0 | 37 (0) | bez zmeny `publish-lag` | — |
| [2026-11-26 05:27](checks/2026-11.md#sk-slov-lex-op-20261126t052751z) | slov-lex-op | 141 | 0 | 0 | 0 | 4 (0) | bez zmeny | — |
| [2026-11-26 05:20](checks/2026-11.md#sk-slov-lex-zz-20261126t052047z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-25 15:11](checks/2026-11.md#sk-banskabystrica-vzn-20261125t151141z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-25 15:04](checks/2026-11.md#sk-slov-lex-zz-20261125t150433z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-25 14:11](checks/2026-11.md#sk-banskabystrica-vzn-20261125t141146z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-25 14:04](checks/2026-11.md#sk-slov-lex-zz-20261125t140440z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-25 13:11](checks/2026-11.md#sk-banskabystrica-vzn-20261125t131144z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-25 13:04](checks/2026-11.md#sk-slov-lex-zz-20261125t130437z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-25 12:11](checks/2026-11.md#sk-banskabystrica-vzn-20261125t121136z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-25 12:04](checks/2026-11.md#sk-slov-lex-zz-20261125t120435z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-25 11:11](checks/2026-11.md#sk-banskabystrica-vzn-20261125t111133z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-25 11:04](checks/2026-11.md#sk-slov-lex-zz-20261125t110435z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-25 10:26](checks/2026-11.md#sk-banskabystrica-vzn-20261125t102629z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-25 10:19](checks/2026-11.md#sk-slov-lex-zz-20261125t101921z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-25 09:11](checks/2026-11.md#sk-banskabystrica-vzn-20261125t091128z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-25 09:04](checks/2026-11.md#sk-slov-lex-zz-20261125t090433z) | slov-lex-zz | 387 | 0 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-25 05:35](checks/2026-11.md#sk-nitra-vzn-20261125t053513z) | nitra-vzn | 128 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-11-25 05:34](checks/2026-11.md#sk-banskabystrica-vzn-20261125t053457z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-25 05:31](checks/2026-11.md#sk-zilina-vzn-20261125t053117z) | zilina-vzn | 80 | 0 | 0 | 0 | 146 (0) | našli sa zmeny `publish-lag` | [26](https://github.com/lexifina/slovakia-law/compare/43e98bfe350e...300810473461) |
| [2026-11-25 05:29](checks/2026-11.md#sk-bratislava-vzn-20261125t052928z) | bratislava-vzn | 42 | 0 | 0 | 0 | 36 (0) | našli sa zmeny `publish-lag` | [26](https://github.com/lexifina/slovakia-law/compare/4ac9db488bb2...43e98bfe350e) |
| [2026-11-25 05:26](checks/2026-11.md#sk-slov-lex-op-20261125t052652z) | slov-lex-op | 144 | 1 | 0 | 0 | 4 (0) | našli sa zmeny | — |
| [2026-11-25 05:19](checks/2026-11.md#sk-slov-lex-zz-20261125t051953z) | slov-lex-zz | 387 | 2 | 0 | 0 | 99 (0) | kontrola zlyhala | — |
| [2026-11-24 15:15](checks/2026-11.md#sk-banskabystrica-vzn-20261124t151540z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-24 15:08](checks/2026-11.md#sk-slov-lex-zz-20261124t150840z) | slov-lex-zz | 383 | 0 | 0 | 0 | 97 (0) | kontrola zlyhala | — |
| [2026-11-24 14:25](checks/2026-11.md#sk-banskabystrica-vzn-20261124t142554z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-24 14:18](checks/2026-11.md#sk-slov-lex-zz-20261124t141849z) | slov-lex-zz | 383 | 0 | 0 | 0 | 97 (0) | kontrola zlyhala | — |
| [2026-11-24 13:13](checks/2026-11.md#sk-banskabystrica-vzn-20261124t131349z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-24 13:06](checks/2026-11.md#sk-slov-lex-zz-20261124t130653z) | slov-lex-zz | 383 | 0 | 0 | 0 | 97 (0) | kontrola zlyhala | — |
| [2026-11-24 12:46](checks/2026-11.md#sk-banskabystrica-vzn-20261124t124602z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-24 12:39](checks/2026-11.md#sk-slov-lex-zz-20261124t123906z) | slov-lex-zz | 383 | 0 | 0 | 0 | 97 (0) | kontrola zlyhala | — |
| [2026-11-24 11:20](checks/2026-11.md#sk-banskabystrica-vzn-20261124t112019z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-24 11:12](checks/2026-11.md#sk-slov-lex-zz-20261124t111253z) | slov-lex-zz | 383 | 0 | 0 | 0 | 97 (0) | kontrola zlyhala | — |
| [2026-11-24 10:16](checks/2026-11.md#sk-banskabystrica-vzn-20261124t101616z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-24 10:09](checks/2026-11.md#sk-slov-lex-zz-20261124t100920z) | slov-lex-zz | 383 | 0 | 0 | 0 | 97 (0) | kontrola zlyhala | — |
| [2026-11-24 09:14](checks/2026-11.md#sk-banskabystrica-vzn-20261124t091456z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-24 09:08](checks/2026-11.md#sk-slov-lex-zz-20261124t090803z) | slov-lex-zz | 383 | 0 | 0 | 0 | 97 (0) | kontrola zlyhala | — |
| [2026-11-24 08:14](checks/2026-11.md#sk-banskabystrica-vzn-20261124t081457z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-24 08:08](checks/2026-11.md#sk-slov-lex-zz-20261124t080803z) | slov-lex-zz | 383 | 0 | 0 | 0 | 97 (0) | kontrola zlyhala | — |
| [2026-11-24 05:55](checks/2026-11.md#sk-nitra-vzn-20261124t055540z) | nitra-vzn | 129 | 0 | 0 | 0 | 3 (0) | bez zmeny | — |
| [2026-11-24 05:55](checks/2026-11.md#sk-banskabystrica-vzn-20261124t055524z) | banskabystrica-vzn | 17 | 0 | 0 | 0 | 152 (0) | kontrola zlyhala `publish-lag` | — |
| [2026-11-24 05:52](checks/2026-11.md#sk-zilina-vzn-20261124t055255z) | zilina-vzn | 91 | 0 | 0 | 0 | 165 (0) | našli sa zmeny `publish-lag` | [32](https://github.com/lexifina/slovakia-law/compare/b69b09f44513...0364327612ef) |
| [2026-11-24 05:51](checks/2026-11.md#sk-bratislava-vzn-20261124t055102z) | bratislava-vzn | 40 | 0 | 0 | 0 | 62 (0) | našli sa zmeny `publish-lag` | [20](https://github.com/lexifina/slovakia-law/compare/9b90557ab86e...b69b09f44513) |
| [2026-11-24 05:48](checks/2026-11.md#sk-slov-lex-op-20261124t054836z) | slov-lex-op | 141 | 0 | 0 | 0 | 3 (0) | bez zmeny `verify-differ` `audit-disagrees` | — |
| [2026-11-24 05:41](checks/2026-11.md#sk-slov-lex-zz-20261124t054134z) | slov-lex-zz | 383 | 0 | 0 | 0 | 97 (0) | kontrola zlyhala | — |
| [2026-11-23 17:18](checks/2026-11.md#sk-nitra-vzn-20261123t171837z) | nitra-vzn | 201 | 0 | 0 | 0 | 3 (0) | našli sa zmeny | [73](https://github.com/lexifina/slovakia-law/compare/e9a12fa57b2b...f41c2c81fb26) |
| [2026-11-23 17:17](checks/2026-11.md#sk-banskabystrica-vzn-20261123t171714z) | banskabystrica-vzn | 46 | 0 | 0 | 0 | 152 (0) | našli sa zmeny `publish-lag` | [6](https://github.com/lexifina/slovakia-law/compare/f580410761d2...e9a12fa57b2b) |
| [2026-11-23 17:10](checks/2026-11.md#sk-zilina-vzn-20261123t171014z) | zilina-vzn | 372 | 0 | 0 | 0 | 190 (0) | našli sa zmeny `publish-lag` | [177](https://github.com/lexifina/slovakia-law/compare/df51033789c7...f580410761d2) |
| [2026-11-23 17:07](checks/2026-11.md#sk-bratislava-vzn-20261123t170746z) | bratislava-vzn | 77 | 0 | 0 | 0 | 77 (0) | našli sa zmeny `publish-lag` | [67](https://github.com/lexifina/slovakia-law/compare/d2fbd4cab2ea...df51033789c7) |
| [2026-11-23 16:47](checks/2026-11.md#sk-slov-lex-op-20261123t164752z) | slov-lex-op | 1105 | 0 | 0 | 0 | 3 (0) | našli sa zmeny `audit-disagrees` | [294](https://github.com/lexifina/slovakia-law/compare/f104dadfe366...d2fbd4cab2ea) |
| [2026-11-23 16:35](checks/2026-11.md#sk-slov-lex-zz-20261123t163552z) | slov-lex-zz | 687 | 0 | 1 | 0 | 97 (0) | našli sa zmeny | — |
| [2026-11-23 01:09](checks/2026-11.md#sk-nitra-vzn-20261123t010929z) | nitra-vzn | 2 | 0 | 0 | 0 | 76 (0) | bez zmeny `publish-lag` | — |
| [2026-11-23 01:09](checks/2026-11.md#sk-banskabystrica-vzn-20261123t010925z) | banskabystrica-vzn | 3 | 0 | 0 | 0 | 158 (0) | bez zmeny `publish-lag` | — |
| [2026-11-23 01:09](checks/2026-11.md#sk-zilina-vzn-20261123t010918z) | zilina-vzn | 6 | 0 | 0 | 0 | 365 (0) | bez zmeny `publish-lag` | — |
| [2026-11-23 01:09](checks/2026-11.md#sk-bratislava-vzn-20261123t010914z) | bratislava-vzn | 4 | 0 | 0 | 0 | 139 (0) | bez zmeny `publish-lag` | — |
| [2026-11-23 01:09](checks/2026-11.md#sk-slov-lex-op-20261123t010912z) | slov-lex-op | 1 | 0 | 0 | 0 | 266 (0) | bez zmeny `publish-lag` | — |
| [2026-11-23 01:08](checks/2026-11.md#sk-slov-lex-zz-20261123t010838z) | slov-lex-zz | 27 | 0 | 0 | 0 | 176 (0) | bez zmeny `publish-lag` | — |

## Overte si to sami

```
python tools/checktrail.py                      # posledná kontrola každého zdroja
python tools/checktrail.py --day 2026-11-23     # všetky kontroly jedného dňa
python tools/checktrail.py --act <id>           # kedy bol predpis zaznamenaný a zverejnený
git log --grep='^Kind: check' --format='%ci %s'  # kontroly v histórii
```

Právnu silu má len oficiálne vydanie; texty tu sú kópie na čítanie a vyhľadávanie.
