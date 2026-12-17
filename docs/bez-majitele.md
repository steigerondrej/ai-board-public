# Jak board běží beze mě

Board má dva pravidelné běhy. Oba běží sám, nikoho se neptá a na nic nečeká. Ráno najdeš výsledek, ne otázku.

| Běh | Kdy (výchozí) | Co udělá | Kde výsledek najdeš |
|---|---|---|---|
| **Ranní káva** (`/ranni-kava`) | pracovní dny 6:00 | analytik projde denní metriky proti pásmům; u odchylky odpovědná role najde příčinu a navrhne akci; kontrolor ověří čísla; Chief of Staff provede jen povolené akce, zbytek dá do fronty | `<firma>/ranni-kava/<datum>.md`, jedna obrazovka |
| **Porada boardu** (`/porada`) | jednou týdně, den podle `rytmus.md` | celá porada: data, stanoviska, kontrola, rozpory, oponent, souhrn k podpisu | `<firma>/porady/<datum>/souhrn.md` |

Čas, den a kanál si nastavíš v `<firma>/rytmus.md` a `<firma>/nastaveni.md`.

## Co board bez tebe smí a co ne

- **Smí:** číst data (jen pro čtení), psát do složky firmy, volat svoje role, a provést akci z katalogu `akce.md`, kterou jsi předem povolil („automaticky“, nebo typ, který už Chief of Staff dělá samostatně podle `autonomie.md`). Vždy v limitu akce a se zápisem do `rozhodnuti.md`.
- **Nesmí:** cokoli dalšího. Nová akce, nic mimo katalog, nic nad limit, nic nevratného. To jde do `fronta.md` s termínem „platí do“; když do té doby nerozhodneš, nic se nestane.
- **Když narazí na zeď** (chybí data, nástroj není povolený): nezastaví se a nezeptá se, zapíše „chybí: …“ a pokračuje bez toho. Uvidíš to v Ranní kávě.
- Povolené nástroje pro běh bez tebe jsou pevný základ plus řádky v `<firma>/opravneni.txt` (konektory jen pro čtení). Nastaví je Antikonzultant při napojení a ty je odsouhlasíš.

## Jak to naplánovat (jednou, při napojení)

**Doporučeno: naplánovaná úloha v aplikaci Claude (desktop, záložka Code).** Scheduled → New task → zapnout „Only on this computer“ → Local folder = tohle repo → plán Weekdays 6:00 → prompt `/ranni-kava` → oprávnění Accept edits. Stejně druhá úloha pro poradu (jednou týdně, prompt `/porada`). Pak u každé jednou dej „Run now“ a čtení z konektorů povol trvale („always allow“), ať se ostré běhy nikdy nezastaví.
- Běží, jen když je aplikace otevřená a počítač vzhůru (v nastavení aplikace zapni „Keep computer awake“). Když počítač spí, běh se přeskočí; po probuzení se pustí jeden zmeškaný (nejvýš 7 dní zpět).
- Zdroj: [Claude Code, Desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks.md).

**Bez aplikace: launchd nebo cron.** Skript `scripts/spust.py ranni-kava` (nebo `porada`) pustí Claude Code bez obrazovky s předem povolenými nástroji; co povolené není, se odmítne a běh pokračuje. Log je v `<firma>/logy/`. Počítač musí být v tu dobu vzhůru. Konektory musí být jednou přihlášené v běžné session (bez obrazovky se přihlásit nejde). Zdroj: [Claude Code, headless](https://code.claude.com/docs/en/headless.md).

**Cloud (`/schedule`) se nehodí:** běží na kopii repa z GitHubu a nevidí složku firmy u tebe.

## Kdo za co odpovídá

- **Chief of Staff** hlídá, že běh doběhl, a v Ranní kávě řekne, co se provedlo a co chybí.
- **Ty** rozhoduješ položky ve frontě, kdy chceš. Odpověď může být ano, ne, nebo uprav.
- **Kontrolor** pustí dál jen čísla se zdrojem a akce v mandátu role.
