
# Projekt Abgabe \- Baby Tools World

Dieses Dokument enthält eine Checkliste mit den wichtigsten Punkten zu den Projektanforderungen. Dabei werden die Anforderungen in mehrere Bereiche/Kategorien aufgeteilt, um den Einstieg in das Projekt ein wenig zu vereinfachen.

Bei deiner Abgabe solltest du uns unbedingt die Credentials für deinen Superuser mitschicken, sodass wir uns auch einloggen und in deiner Baby Tools World umschauen können  
→ Die Zugangsdaten als **Kommentar bei der Abgabe** im Campus mitschicken, **nicht** im Repository speichern

Für Code-Projekte solltest du immer folgendermaßen vorgehen:

1. Lege dir einen Fork unseres Repository in deinen Github Namespace an  
2. Entferne die Fork-Eigenschaft deines Repositories  
3. Erzeuge einen Feature-Branch **add-product-tags** für die Implementierung in deinem Repository  
4. Auf deinem Feature-Branch erbringst du alle Entwicklungsleistungen. Du solltest für den Feature-Branch einen **Pull-Request** anlegen, den du uns für ein Code-Review zusenden kannst. Der Feature-Branch soll dabei solange erhalten bleiben, bis die Mentoren das Projekt und damit den Feature-Branch zum Merge freigeben.

1. ## **Repository** {#repository}

### **.gitignore**

- [X] Die gitignore Datei ignoriert alle File-Patterns, die für Python Projekte üblicherweise ignoriert werden  
- [X] Achte darauf, die virtuelle Umgebung auch als Teil der gitignore aufzunehmen  
- [X] Achte darauf, dass die .gitignore Datei auch Umgebungsvariablen (.env Dateien) ignoriert. Dabei ist es egal ob die Datei .env, local.env, development.env, oder Ähnlich heißt.  
  - [X] Die einzige Ausnahme von dieser Regel ist die Datei example.env

### **README.md**

- [X] Die README beginnt mit einer Überschrift vom Typ H1 \-\> Repository/Projekt Name  
- [X] Die README enthält direkt zu Beginn eine Beschreibung des Repositories, ohne dabei zu technisch zu werden. Diese Beschreibung sollte nicht mehr als 2-5 Sätze umfassen.  
- [X] Eine Sektion "Quickstart" sollte als Teil der README enthalten sein. Hier sollen kurz die Voraussetzungen genannt und eine Schnellstart-Anleitung beschrieben sein.  
- [X] Es soll eine Sektion “Usage” geben, in der eine erweiterte Benutzung, Konfiguration der Anwendung beschrieben wird

### **Django Code**

- [X] products/models.py:  
  - [X] Erweitere die models.py so, dass dort ein Model Names Tag existiert, welches folgende Attribute enthält:  
    - [X] name  
    - [X] id (wird automatisch von django vergeben)  
    - [X] created\_at (soll automatisch erzeugt werden) \- **diese Eigenschaft ist read-only**  
    - [X] updated\_at (soll automatisch erzeugt werden)  \- **diese Eigenschaft ist read-only**  
  - [X] Erweitere das Product Model so, dass dort eine weitere Eigenschaft tags existiert. Diese Tags sollen eine ManyToMany Verknüpfung zu den Tags über die ID haben  
    - [X] tags können beim Product nicht gesetzt/leer sein, d.h. tags sind nicht zwingend für Produkte notwendig

    

- [X] products/templates/product.html (Django Template Language)  
  - [X] Erweitere das product.html so, dass unter der Rating Summary die Product Tags gerendert werden  
    - [X] In der Produktdetails Seite sollen auf der Karte des Produkts unten über dem “Kaufen” Button die Tags angezeigt werden, die mit einem Produkt verknüpft sind  
    - [X] über den Tags soll eine Überschrift mit dem label “Product-Tags” angezeigt werden  
    - [X] Falls ein Produkt **keine** tags hat, soll in der entsprechenden Sektion die Überschrift angezeigt werden und darunter ein Label “no tags available”  
        
- [X] products/admin.py  
  - [X] Erweitere das Admin Template so, dass das Tag Model über die Oberfläche von Django sichtbar ist, bzw. im Admin Panel neue Tag Objekte angelegt bzw. verwaltet werden können  
    - [X] Importiere die models.tag Klasse  
    - [X] Registriere das Tag Model  
    - [X] Erweitere das ProductAdmin mit einem Filter   
        
        
        
        
- [X] products/views.py  
  - [X] Erweitere die views.py so, dass folgendes gilt:  
    - [X] Nach dem erfolgreichen Abschicken einer Bewertung sollen alle Formularfelder (Rating-Stars und Kommentar-Text) geleert werden

### **requirements.txt**

- [X] Alle Paketabhängigkeiten wurden in der requirements.txt erfasst  
- [X] Die requirements.txt enthält nur Pakete mit einer gepinnten Version

2. ## **Code-Style** {#code-style}

- [X] Der Python Code sollte PEP 8 als Code-Style Standard implementieren, dazu kannst du ein Linting Tool verwenden wie bspw. flake8. Mehr Informationen:  
  - [X] PEP 8 Style-Guide for Python [https\://peps.python.org/pep-0008/](https://peps.python.org/pep-0008/)   
  - [X] Flake 8 Dokumentation [https\://flake8.pycqa.org/en/latest/](https://flake8.pycqa.org/en/latest/)   
- [X] Folgende Namenskonventionen solltest du berücksichtigen:  
  - [X] Klassennamen \-\> PascalCase  
  - [X] Variablen \-\> snake\_case  
- [X] Deine Python Funktionen sollten type-hints für Funktionsparameter, Rückgabe-Werte, und Variablen verwenden  
- [X] Dein Python Code sollte Doc-Strings an jeder Funktion enthalten, die beschreiben, was die Funktion tut, welche Parameter sie erhalten kann, bzw. welchen Return Value man erwarten kann.

3. ## **Dokumentation**

### **Allgemeines**

In dieser Sektion findest du Hinweise hinsichtlich der erwarteten Dokumentation deines Projektes. Die folgenden Punkte sollen dir helfen, bei deiner Dokumentation möglichst nichts zu vergessen, was es zu beachten gilt.

- [X] Die Sprache der Dokumentation (README/Code-Comments) ist **Englisch**  
- [X] Die Dokumentation sollte in vollständigen Sätzen formuliert sein, zum Beispiel in der README Datei eines Repositories  
  - [X] Bei längeren Dokumentationen wird ein eigenständiger Ordner ***docs*** im Repository angelegt, der die Dokumentation enthält.

#### 

4. ## **Hinweise**

### **Allgemeine Hinweise**

- [X] Du solltest dein Projekt mit einer virtuellen Umgebung aufsetzen und betreiben  
- [X] Bei Fragen oder Unklarheiten komm’ gern auf uns zu und wende dich mit dem Ticketsystem an uns.  
- [X] Du kannst die offizielle Dokumentation zu Django oder Python jederzeit verwenden. Solltest du Fragen zur Dokumentation haben achte darauf, uns einen Link zur Doku mitzuschicken.  
  - [X] Django Dokumentation: [https\://docs.djangoproject.com/en/5.2/](https://docs.djangoproject.com/en/5.2/)   
  - [X] Python Dokumentation: [https\://docs.python.org/3/](https://docs.python.org/3/)   
- [X] Du solltest vor der Abgabe deine Anwendung mindestens einmal bei dir gestartet und alles getestet haben \-\> also auf deinem Computer  
- [X] Zusätzlich zu deinem GitHub Repository solltest du ein kurzes Loom Video (maximal 5min.) aufnehmen und bereitstellen, indem du kurz deine Abgabe zeigst und vorstellst was du getan hast \- dabei musst du nicht alle Details erwähnen, jedoch sollst du auf alle relevanten Schritte kurz eingehen und diese zeigen.  
- [X] Die Migrationen sind nach deinen Änderungen erstellt und angewendet

### **Testing**

Bevor Du dein Projekt einreichst, solltest du die folgenden Dinge sicherstellen 

und getestet haben:

- [X] Die Baby Tools World ist erreichbar unter der Adresse \<DEINE\_VM\_IP\>:8000  
- [X] Die Applikation zeigt dir Produkte und Kategorien an  
  - [X] Du kannst auf einer Produktseite mehr Infos zu einem Produkt, sowie dessen Tag sehen.  
- [X] Du kannst über das Admin-Panel neue Produkte, Kategorien, sowie Tags anlegen.  
- [X] Das Kommentarfeld ist nach dem Absenden geleert  
- [X] Du kannst dein Container Image mit Hilfe des Befehls in der README erzeugen  
- [X] Du kannst den Container mit Hilfe der README starten und die Applikation wieder im Browser erreichen.