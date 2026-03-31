
# NDW Financieel Management Systeem

## Achtergrond

Een Django-applicatie waarin:

- Epic owners hun portfolio epics financieel managen
- Controllers financiële inzichten kunnen genereren  

 

## Doel van de Applicatie 

De budgetten op portfolio niveau beheren, en inzichten maken.

Op portfolio niveau hebben we te maken met:
- Portfolio epics
- Portfolio features (1:n op portfolio)
- Budget kosten: (1:n op features). Op portfolio feature niveau kunnen we een of meerdere budget lasten vastleggen.



## Wensen

* Django admin interface
* maak het mogelijk om portfolio epics, portfolio features en budgetten te beheren
* gebruik eventueel de bijgevoegde json files om data in de applicatie te krijgen
* Denk goed na over welke functionaliteit je de gebruikers zou willen bieden en of je andere ideeen hebt met betrekking tot deze wensen.

Specifieke wensen: 
* een budget last kan gemarkeerd worden als gecontroleerd (checked) (nice to have: alleen een controller mag de is gecontroleerd vinkje zetten)
* een budget last kan alleen gemarkeerd worden als gecontroleerd als zowel de uren als het geld bedrag ingevuld zijn
* budget lasten die gecontroleerd zijn mogen niet langer gewijzigd worden
* maak het mogelijk voor de gbruiker om een bulk aan portfolio features te markeren als contract signed (admin action: contract signed)
* maak het mogelijk voor de gebruikers om inzicht te krijgen in welke features horen bij een portfolio epic
* maak het mogelijk voor de gebruikers om inzicht te krijgen in de budget totalen per feature




## Data structuur

Rollen: (groepen gebruikers)
- Epic owner
- Controller
- Gebruiker

Tabellen:
* Portfolio
* Features
* Feature kosten


features: 

	admin action: contract signed
    totale totalen per feature