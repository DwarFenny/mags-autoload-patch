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
- **Without opening the inventory** (optional, works with or without AML, off by default): enable
  *Use without opening the inventory* in MCM, then hold **Alt** (or Ctrl, Shift,
  or any key you bind) with the Autoload / Balance / Unload key, or choose
  *Key alone* to use the key with no combination.
- **Magazine marks** (built in): right-click a magazine in the inventory and
  choose the first entry, **Mark magazine**, to set FMJ, AP or HP (Buckshot, Slug
  or AP for shotguns). The magazine icon shows a colored label such as `FMJ`,
  and the tooltip shows a colored line such as `Marked as FMJ`. The mark is
  stored in the magazine data and survives weapon insertion and save/load. This
  also works with the original GAMMA Mags Reloaded by Andtheherois, which has no
  mark menu of its own; the mod shows no second menu when the Priler fork
  already provides one.
- **Loading spinner and counter:** while magazines are loaded or unloaded, an
  animated amber radiation spinner and a fill gauge appear on the active
  magazine icon, and a spinner with a live `loaded / capacity` round counter
  appears in the middle of the screen. The counter color matches the spinner.
  The spinner uses our own textures. Hover a loading magazine to see the cancel
  X (the spinner turns red); left-click it to cancel the loading or unloading,
  also on the original host without the Priler fork.
- **AML on the original host:** the original GAMMA Mags Reloaded by
  Andtheherois does not expose the AML API. This mod adds the needed
  compatibility at runtime, so Animated Magazine Loading works without the
  Priler fork and without editing the original mod files.

### Install

1. Download the ZIP from [Releases](https://github.com/DwarFenny/mags-autoload-patch/releases).
2. In MO2: **Install a mod from archive**, select the ZIP.
3. FOMOD page 1, choose the compatible magazine mod:
   - **Mags Reloaded by Priler** (default)
   - **Mags Reloaded** (original 1.05 by Andtheherois)
   - **Mags Redux** (compatibility placeholder: it installs the mod, but Mags Redux compatibility is not implemented yet)
4. FOMOD page 2, choose the spinner:
   - Priler host: **Original Spinner by Priler** (default), **Custom Spinner**, or **No spinner**
   - Mags Reloaded / Mags Redux host: **Custom Spinner** (default) or **No spinner**
5. Enable the mod.

**Requires** GAMMA Mags Reloaded: the original 1.05 by Andtheherois or the
Priler 1.05 fork. **For AML:** the mod adds AML compatibility automatically for
the original host. Set **Load behavior** to **Individual** in Mags Reloaded MCM.
On the Priler fork, also enable **AML Compatibility** there; in MO2 place
**[Working for Animated Magazine Load]** below **GAMMA.Mags.Reloaded-1.05**.

Links:
- https://github.com/Priler/GAMMA-Mags-Reloaded <- recommended fork with its own spinner and marks
- https://github.com/Verdatim25/Dynamic-Reload-Speeds
- https://www.moddb.com/addons/ammocheck-enhanced
- https://www.moddb.com/mods/stalker-anomaly/addons/animated-magazine-loading-beta

The `v0.4.0-rc.4` MO2 archive is an optional pre-release for testing, not a stable update.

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
- **Bez otwierania ekwipunku** (opcjonalnie, działa z AML i bez AML, domyślnie wyłączone):
  włącz w MCM *Używaj bez otwierania ekwipunku*, potem przytrzymaj **Alt** (albo
  Ctrl, Shift lub własny klawisz) razem z klawiszem Autoload / Balansowanie /
  Rozładowanie, albo wybierz *Sam klawisz*, żeby użyć klawisza bez kombinacji.
- **Oznaczenia magazynków** (wbudowane): kliknij magazynek PPM w ekwipunku i
  wybierz pierwszą pozycję, **Oznacz magazynek**, żeby ustawić FMJ, AP lub HP
  (dla strzelb śrut, loftka lub AP). Podpowiedź magazynka pokazuje kolorową
  linię, np. `Oznaczono jako FMJ`. Oznaczenie zapisuje się w danych magazynka
  i przetrwa włożenie do broni oraz zapis/wczytanie. Działa też z oryginalnym
  GAMMA Mags Reloaded Andtheheroisa, który nie ma własnego menu oznaczeń; mod
  nie pokazuje drugiego menu, gdy fork Prilera już je zapewnia.
- **Spinner i licznik naboi:** podczas ładowania lub rozładowywania magazynków
  na ikonie aktywnego magazynka pojawia się bursztynowy spinner (obracający się
  znak promieniowania), a na środku ekranu spinner z licznikiem naboi na żywo
  `załadowane / pojemność`. Kolor licznika pasuje do spinnera. Spinner korzysta
  z własnych tekstur. Najedź na ładowany magazynek, aby zobaczyć krzyżyk
  anulowania (spinner zmienia się na czerwony); kliknij LPM, aby przerwać
  ładowanie lub rozładowywanie, także na oryginalnym hoście bez forka Prilera.
- **AML na oryginalnym hoście:** oryginalny GAMMA Mags Reloaded Andtheheroisa
  nie udostępnia API AML. Mod dodaje potrzebną kompatybilność w czasie gry, więc
  Animated Magazine Loading działa bez forka Prilera i bez edycji plików
  oryginalnego moda.

### Instalacja

1. Pobierz ZIP z zakładki [Releases](https://github.com/DwarFenny/mags-autoload-patch/releases).
2. W MO2: **Install a mod from archive**, wskaż ZIP.
3. Strona FOMOD 1, wybierz zgodny mod magazynków:
   - **Mags Reloaded by Priler** (domyślnie)
   - **Mags Reloaded** (oryginalny 1.05 od Andtheheroisa)
   - **Mags Redux** (opcja zgodności: instaluje mod, ale zgodność z Mags Redux nie jest jeszcze zrobiona)
4. Strona FOMOD 2, wybierz spinner:
   - host Prilera: **Original Spinner by Priler** (domyślnie), **Custom Spinner** albo **No spinner**
   - host Mags Reloaded / Mags Redux: **Custom Spinner** (domyślnie) albo **No spinner**
5. Włącz mod.

**Wymaga** GAMMA Mags Reloaded: oryginalnego 1.05 od Andtheheroisa albo forka
Prilera 1.05. **Dla AML:** mod automatycznie dodaje kompatybilność z AML dla
oryginalnego hosta. W MCM Mags Reloaded ustaw **Load behavior** na **Individual**.
Na forku Prilera włącz tam też **AML Compatibility**; w MO2 umieść
**[Working for Animated Magazine Load]** poniżej **GAMMA.Mags.Reloaded-1.05**.

Linki:
- https://github.com/Priler/GAMMA-Mags-Reloaded <- polecany fork z własnym spinnerem i oznaczeniami
- https://github.com/Verdatim25/Dynamic-Reload-Speeds
- https://www.moddb.com/addons/ammocheck-enhanced
- https://www.moddb.com/mods/stalker-anomaly/addons/animated-magazine-loading-beta

Archiwum MO2 `v0.4.0-rc.4` jest opcjonalną wersją testową, nie stabilną aktualizacją.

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
