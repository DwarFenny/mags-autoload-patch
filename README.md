# Mags Autoload Patch

**English** · [Polski](#polski)

## English

One-key magazine management for S.T.A.L.K.E.R. GAMMA. For GAMMA Mags
Reloaded and, optionally, Animated Magazine Loading (AML).

- **Autoload** (default **B**): tops up incomplete Loadout magazines with the ammo
  already inside them, or the magazine mark.
- **Balance** (off by default): evens out ammo across compatible Loadout
  magazines. Uses loose ammo first and unloads only the surplus.
- **Unload** (off by default, default **C**): unloads magazines outside the Loadout.
- **AML:** the queue keeps running after you close the inventory. Only you stop
  it: press fire, draw a weapon, jump or use an item. Taking damage does not.
  Pressing fire also draws your last weapon. Sprint behavior is configurable.
- **Without opening the inventory** (optional, needs AML, off by default): enable
  *Use without opening the inventory* in MCM, then hold **Alt** (or Ctrl, Shift,
  or any key you bind) with the Autoload / Balance / Unload key, or choose
  *Key alone* to use the key with no combination.

### Install

1. Download the ZIP from [Releases](https://github.com/DwarFenny/mags-autoload-patch/releases).
2. In MO2: **Install a mod from archive**, select the ZIP, enable the mod.

**Requires** GAMMA Mags Reloaded by Priler and it's requirements.

Links: 
- https://github.com/Priler/GAMMA-Mags-Reloaded <- Hard Requirement without this mod will not work!
- https://github.com/Verdatim25/Dynamic-Reload-Speeds
- https://www.moddb.com/addons/ammocheck-enhanced
- https://www.moddb.com/mods/stalker-anomaly/addons/animated-magazine-loading-beta

### Settings and troubleshooting

Options → MCM → Mags Autoload: Autoload, Balancing, Unloading, AML / Field mode, and Reports & diagnostics tabs.

- **Queue stops after closing the inventory:** raise *Inventory-close grace period*.
- **Weapon drawn and holstered between magazines while balancing:** set
  *Pause between magazines while balancing* to `0`. If rounds get missed, use 50-100 ms.
- **Bug report:** enable *Debug* in MCM, reproduce once, attach your `xray_*.log`
  in an [issue](https://github.com/DwarFenny/mags-autoload-patch/issues).

Changes: [CHANGELOG.md](CHANGELOG.md).

## Polski

Zarządzanie magazynkami jednym klawiszem w S.T.A.L.K.E.R. GAMMA dla GAMMA
Mags Reloaded i, opcjonalnie, z Animated Magazine Loading (AML).

- **Autoload** (domyślnie **B**): doładowuje niepełne magazynki Loadoutu
  amunicją, która już w nich jest, lub zgodną z oznaczeniem magazynka.
- **Balansowanie** (domyślnie wyłączone): wyrównuje amunicję w zgodnych
  magazynkach Loadoutu. Najpierw zużywa luźne naboje, wyciąga tylko nadwyżkę.
- **Rozładowywanie** (domyślnie wyłączone, klawisz **C**): rozładowuje
  magazynki spoza Loadoutu.
- **AML:** kolejka działa dalej po zamknięciu ekwipunku. Przerywasz ją tylko Ty:
  strzał, wyciągnięcie broni, skok lub użycie przedmiotu. Obrażenia jej nie
  przerywają. Strzał wyciąga też ostatnią broń. Zachowanie podczas sprintu
  ustawisz w MCM.
- **Bez otwierania ekwipunku** (opcjonalnie, wymaga AML, domyślnie wyłączone):
  włącz w MCM *Używaj bez otwierania ekwipunku*, potem przytrzymaj **Alt** (albo
  Ctrl, Shift lub własny klawisz) razem z klawiszem Autoload / Balansowanie /
  Rozładowanie, albo wybierz *Sam klawisz*, żeby użyć klawisza bez kombinacji.

### Instalacja

1. Pobierz ZIP z zakładki [Releases](https://github.com/DwarFenny/mags-autoload-patch/releases).
2. W MO2: **Install a mod from archive**, wskaż ZIP, włącz mod.

**Wymaga** GAMMA Mags Reloaded od Priler.

Linki:
- https://github.com/Priler/GAMMA-Mags-Reloaded <- Bez tego mod nie zadziała!
- https://github.com/Verdatim25/Dynamic-Reload-Speeds
- https://www.moddb.com/addons/ammocheck-enhanced
- https://www.moddb.com/mods/stalker-anomaly/addons/animated-magazine-loading-beta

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
