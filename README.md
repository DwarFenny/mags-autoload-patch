# Mags Autoload Patch

**English** · [Polski](#polski)

## English

One-key magazine management for S.T.A.L.K.E.R. GAMMA. For GAMMA Mags
Reloaded and, optionally, Animated Magazine Loading (AML).

- **Autoload** (default **B**): tops up incomplete Loadout magazines with the ammo
  already inside them, or the magazine mark.
- **Refill active weapon magazine** (default **K**): ejects the magazine from the
  equipped weapon, tops it up, then reloads it. This is a separate action; **B**
  keeps its existing Loadout behavior. Immersive Ammo Check can optionally run
  before the magazine is ejected. Empty unmarked magazines are skipped, and
  marked-ammo conflicts follow the existing MCM setting.
- **Balance** (off by default): evens out ammo across compatible Loadout
  magazines. Uses loose ammo first and unloads only the surplus.
- **Unload** (off by default, default **C**): unloads magazines outside the Loadout.
- **AML:** the queue keeps running after you close the inventory. Only you stop
  it: press fire, draw a weapon, jump or use an item. Taking damage does not.
  Pressing fire also draws your last weapon. Sprint behavior is configurable.
  The sprint setting also applies to manual AML magazine loading and unloading.
- **Without opening the inventory** (optional, needs AML, off by default): enable
  *Use without opening the inventory* in MCM, then hold **Alt** (or Ctrl, Shift,
  or any key you bind) with the Autoload / Balance / Unload key, or choose
  *Key alone* to use the key with no combination.

### Install

1. Download the ZIP from [Releases](https://github.com/DwarFenny/mags-autoload-patch/releases).
2. In MO2: **Install a mod from archive**, select the ZIP, enable the mod.

**Requires** GAMMA Mags Reloaded 1.05. **For AML:** in Mags Reloaded MCM enable
**AML Compatibility** and set **Load behavior** to **Individual**; in MO2 place
**[Working for Animated Magazine Load]** below **GAMMA.Mags.Reloaded-1.05**.

The `v0.3.0-rc.1` MO2 archive is an optional pre-release for testing, not a stable update.

### Settings and troubleshooting

Options → MCM → Mags Autoload: Autoload, Balancing, Unloading, AML / Field mode, and Reports & diagnostics tabs.

- **Queue stops after closing the inventory:** raise *Inventory-close grace period*.
- **Weapon drawn and holstered between magazines while balancing:** set
  *Pause between magazines while balancing* to `0`. If rounds get missed, use 50-100 ms.
- **Bug report:** enable *Debug* in MCM, reproduce once, attach your `xray_*.log`
  in an [issue](https://github.com/DwarFenny/mags-autoload-patch/issues).

Changes: [CHANGELOG.md](CHANGELOG.md).

### Development tests

```powershell
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
```

## Polski

Zarządzanie magazynkami jednym klawiszem w S.T.A.L.K.E.R. GAMMA dla GAMMA
Mags Reloaded i, opcjonalnie, z Animated Magazine Loading (AML).

- **Autoload** (domyślnie **B**): doładowuje niepełne magazynki Loadoutu
  amunicją, która już w nich jest, lub zgodną z oznaczeniem magazynka.
- **Doładowanie magazynka aktywnej broni** (domyślnie **K**): wyjmuje magazynek
  z trzymanej broni, uzupełnia go i wkłada z powrotem. To osobna akcja —
  **B** nadal działa bez zmian dla magazynków Loadoutu. Opcjonalnie przed
  wyjęciem magazynka można uruchomić Immersive Ammo Check. Puste magazynki bez
  oznaczenia są pomijane, a konflikty oznaczeń podlegają istniejącej opcji MCM.
- **Balansowanie** (domyślnie wyłączone): wyrównuje amunicję w zgodnych
  magazynkach Loadoutu. Najpierw zużywa luźne naboje, wyciąga tylko nadwyżkę.
- **Rozładowywanie** (domyślnie wyłączone, klawisz **C**): rozładowuje
  magazynki spoza Loadoutu.
- **AML:** kolejka działa dalej po zamknięciu ekwipunku. Przerywasz ją tylko Ty:
  strzał, wyciągnięcie broni, skok lub użycie przedmiotu. Obrażenia jej nie
  przerywają. Strzał wyciąga też ostatnią broń. Zachowanie podczas sprintu
  ustawisz w MCM; ustawienie obejmuje również ręczne ładowanie i rozładowywanie
  magazynków przez AML.
- **Bez otwierania ekwipunku** (opcjonalnie, wymaga AML, domyślnie wyłączone):
  włącz w MCM *Używaj bez otwierania ekwipunku*, potem przytrzymaj **Alt** (albo
  Ctrl, Shift lub własny klawisz) razem z klawiszem Autoload / Balansowanie /
  Rozładowanie, albo wybierz *Sam klawisz*, żeby użyć klawisza bez kombinacji.

### Instalacja

1. Pobierz ZIP z zakładki [Releases](https://github.com/DwarFenny/mags-autoload-patch/releases).
2. W MO2: **Install a mod from archive**, wskaż ZIP, włącz mod.

**Wymaga** GAMMA Mags Reloaded 1.05. **Dla AML:** w MCM Mags Reloaded włącz
**AML Compatibility** i ustaw **Load behavior** na **Individual**; w MO2 umieść
**[Working for Animated Magazine Load]** poniżej **GAMMA.Mags.Reloaded-1.05**.

Archiwum MO2 `v0.3.0-rc.1` jest opcjonalną wersją testową, nie stabilną aktualizacją.

### Ustawienia i rozwiązywanie problemów

Options → MCM → Mags Autoload: zakładki Autoładowanie, Równoważenie, Rozładowywanie, AML / tryb poza ekwipunkiem oraz Raporty i diagnostyka.

- **Kolejka kończy się po zamknięciu ekwipunku:** zwiększ *Czas tolerancji po
  zamknięciu ekwipunku*.
- **Broń jest wyciągana i chowana między magazynkami przy balansowaniu:** ustaw
  *Przerwę między magazynkami przy balansowaniu* na `0`. Jeśli pomijane są naboje,
  ustaw 50-100 ms.
- **Zgłoszenie błędu:** włącz *Debug* w MCM, odtwórz problem raz i dołącz
  `xray_*.log` w [issue](https://github.com/DwarFenny/mags-autoload-patch/issues).

Zmiany: [CHANGELOG.md](CHANGELOG.md).

### Testy dla programistów

```powershell
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
```
