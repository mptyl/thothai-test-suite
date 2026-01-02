# ThothAI Tests

Questo progetto contiene la suite di test end-to-end per ThothAI, realizzata utilizzando **Playwright** e **Pytest**.
L'architettura segue il design pattern **Page Object Model (POM)** per mantenere il codice dei test pulito, manutenibile e scalabile.

## Struttura del Progetto

*   **`tests/`**: Contiene i file dei test effettivi (es. `test_login.py`).
*   **`pages/`**: Contiene le classi Page Object che mappano le pagine web e le loro interazioni (es. `login_page.py`).
*   **`utils/`**: Funzioni di utilità condivise.
*   **`config/`**: File di configurazione e segreti (es. `settings.json`, `secrets.json`).
*   **`data/`**: Dati di test statici (es. `scenarios.json`).
*   **`conftest.py`**: Fixture di Pytest per la configurazione del browser, autenticazione e gestione dello stato.
*   **`run_tests.py`**: Wrapper per eseguire i test facilmente.

## Prerequisiti

Il progetto utilizza [uv](https://github.com/astral-sh/uv) per la gestione delle dipendenze. Assicurati di averlo installato.

```bash
# Sincronizza le dipendenze
uv sync
```

## Esecuzione dei Test

Puoi eseguire i test utilizzando lo script wrapper incluso o direttamente tramite `uv`.

### Usare lo script wrapper

```bash
python run_tests.py
```

Lo script wrapper esegue il **test di gestione colonne** (`test_columns.py`), che è il primo test della suite generale.

### Usare direttamente uv

```bash
# Esegui il test delle colonne (primo test della suite)
uv run pytest tests/test_columns.py -v --html=report.html

# Esegui tutti i test disponibili
uv run pytest tests/ -v --html=report.html

# Esegui test specifici
uv run pytest tests/test_workflows.py -v
```


## Scrivere Nuovi Test

### 1. Metodo Manuale (Consigliato)

L'approccio consigliato è definire nuovi Page Object in `pages/` e poi utilizzarli nei test in `tests/`.

**Esempio:**

1.  Crea `pages/dashboard_page.py`:
    ```python
    from playwright.sync_api import Page
    
    class DashboardPage:
        def __init__(self, page: Page):
            self.page = page
            self.welcome_message = page.locator("h1.welcome")
        
        def get_welcome_text(self):
            return self.welcome_message.inner_text()
    ```

2.  Crea `tests/test_dashboard.py`:
    ```python
    from pages.dashboard_page import DashboardPage
    
    def test_dashboard_welcome(page):
        dashboard = DashboardPage(page)
        # La fixture 'page' gestisce automaticamente il login (vedi conftest.py)
        page.goto("/dashboard")
        assert "Welcome" in dashboard.get_welcome_text()
    ```

### 2. Usare Playwright Codegen

Playwright offre uno strumento potente chiamato "codegen" che registra le tue interazioni con il browser e genera automaticamente il codice del test.

#### Senza Codegen (Scrittura manuale)
Come descritto sopra, ispezioni manualmente gli elementi del DOM (tasto destro -> Ispeziona) e scrivi i selettori nelle tue classi Page Object. Questo offre il massimo controllo e pulizia del codice.

#### Con Codegen (Generazione automatica)
Puoi usare codegen per generare rapidamente bozze di test o per trovare selettori difficili.

**Comando base:**

```bash
uv run playwright codegen --load-storage=state.json <url_target>
```

**Esempio:**

```bash
uv run playwright codegen --load-storage=state.json http://localhost:8040
```

Si aprirà un browser. Ogni clic o digitazione verrà registrato in una finestra separata che mostra il codice Python generato.

**Come integrare il codice generato:**

1.  Copia il codice generato dalla finestra dell'inspector.
2.  **NON** incollare tutto il codice direttamente in un file di test. Invece:
    *   Identifica i **selettori** (es. `page.get_by_role(...)`) e spostali nella classe **Page Object** corrispondente in `pages/`.
    *   Identifica le **azioni** (es. `.click()`, `.fill()`) e creane dei metodi nel Page Object.
    *   Usa questi metodi nel tuo file di test in `tests/`.

**Nota:** Il codice generato da codegen include spesso `page.goto(...)` e setup del browser. Nel nostro framework, queste parti sono gestite da `conftest.py` e dalle fixture, quindi dovresti ignorarle e prendere solo la parte logica dell'interazione con la pagina.
