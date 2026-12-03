# Mags Autoload Patch

**English** · [Polski](#polski)

## English

One-key magazine management for S.T.A.L.K.E.R. GAMMA. Works with GAMMA Mags
Reloaded and, optionally, Animated Magazine Loading (AML).

- **Autoload** (default **B**): tops up incomplete Loadout magazines with the ammo
  already inside them, or the magazine mark.
- **Balance** (off by default): evens out ammo across compatible Loadout
  magazines. Uses loose ammo first and unloads only the surplus.
- **Unload** (off by default, default **C**): unloads magazines outside the Loadout.
- **AML:** the queue keeps running after you close the inventory. Only you stop
  it: draw a weapon, jump or use an item. Taking damage does not. Sprint
  behavior is configurable.

### Install

1. Download the ZIP from [Releases](https://github.com/DwarFenny/mags-autoload-patch/releases).
2. In MO2: **Install a mod from archive**, select the ZIP, enable the mod.

**Requires** GAMMA Mags Reloaded 1.05. **For AML:** in Mags Reloaded MCM enable
**AML Compatibility** and set **Load behavior** to **Individual**; in MO2 place
**[Working for Animated Magazine Load]** below **GAMMA.Mags.Reloaded-1.05**.

### Settings and troubleshooting

Options → MCM → Mags Autoload: keys, balancing, unloading, speed, sprint behavior.

- **Queue stops after closing the inventory:** raise *Inventory-close grace period*.
- **Weapon drawn and holstered between magazines while balancing:** set
  *Pause between magazines while balancing* to `0`. If rounds get missed, use 50-100 ms.
- **Bug report:** enable *Debug* in MCM, reproduce once, attach your `xray_*.log`
  in an [issue](https://github.com/DwarFenny/mags-autoload-patch/issues).

Changes: [CHANGELOG.md](CHANGELOG.md).

## Polski

Zarządzanie magazynkami jednym klawiszem w S.T.A.L.K.E.R. GAMMA. Działa z GAMMA
Mags Reloaded i, opcjonalnie, z Animated Magazine Loading (AML).

- **Autoload** (domyślnie **B**): doładowuje niepełne magazynki Loadoutu
  amunicją, która już w nich jest, lub zgodną z oznaczeniem magazynka.
- **Balansowanie** (domyślnie wyłączone): wyrównuje amunicję w zgodnych
  magazynkach Loadoutu. Najpierw zużywa luźne naboje, wyciąga tylko nadwyżkę.
- **Rozładowywanie** (domyślnie wyłączone, klawisz **C**): rozładowuje
  magazynki spoza Loadoutu.
- **AML:** kolejka działa dalej po zamknięciu ekwipunku. Przerywasz ją tylko Ty:
  wyciągnięcie broni, skok lub użycie przedmiotu. Obrażenia jej nie przerywają.
  Zachowanie podczas sprintu ustawisz w MCM.

### Instalacja

1. Pobierz ZIP z zakładki [Releases](https://github.com/DwarFenny/mags-autoload-patch/releases).
2. W MO2: **Install a mod from archive**, wskaż ZIP, włącz mod.

**Wymaga** GAMMA Mags Reloaded 1.05. **Dla AML:** w MCM Mags Reloaded włącz
**AML Compatibility** i ustaw **Load behavior** na **Individual**; w MO2 umieść
**[Working for Animated Magazine Load]** poniżej **GAMMA.Mags.Reloaded-1.05**.

### Ustawienia i rozwiązywanie problemów

Options → MCM → Mags Autoload: klawisze, balansowanie, rozładowywanie, prędkość, sprint.

- **Kolejka kończy się po zamknięciu ekwipunku:** zwiększ *Czas tolerancji po
  zamknięciu ekwipunku*.
- **Broń jest wyciągana i chowana między magazynkami przy balansowaniu:** ustaw
  *Przerwę między magazynkami przy balansowaniu* na `0`. Jeśli pomijane są naboje,
  ustaw 50-100 ms.
- **Zgłoszenie błędu:** włącz *Debug* w MCM, odtwórz problem raz i dołącz
  `xray_*.log` w [issue](https://github.com/DwarFenny/mags-autoload-patch/issues).

Zmiany: [CHANGELOG.md](CHANGELOG.md).
