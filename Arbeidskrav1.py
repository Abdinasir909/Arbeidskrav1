# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""


# Oppgaven
"""
Anta at du skal kjøpe bil. Det står mellom elbil og bensinbil, og du ønsker å sammenlikne de årlige kostnadene ved elbil sammenliknet med bensinbil.

Lag et Python-program som beregner og presenterer (viser) de årlige totalkostnadene for elbil og for bensinbil samt årlig kostnadsdifferanse basert på informasjonen gitt nedenfor. Du kan her for enkelhets skyld se bort fra kostnader som renter på billån og verditap (du har da egentlig antatt at slike kostnader er like for elbil og bensinbil).

Nedenfor er informasjon som programmet skal baseres på (som selvsagt kan diskuteres, men ikke ifm. denne oppgaven :-)

Du kan selv velge antall kjørte km/år ut fra din typiske bilbruk. Ev. (hvis du ikke har bil) kan du anta 10.000 km.
Forsikring: Elbil: 5000 kr/år. Bensinbil: 7500 kr/år.
Trafikkforsikringsavgift: 8,38 kr/dag for både elbil og bensinbil.
Drivstoffbruk: Elbil: 0,2 kWh/km. Strømpris (antar kun hjemmelading): 2.00 kr/kWh. Bensinbil: 1,0 kr/km.
Bomavgift: Elbil: 0,1 kr/km. Bensinbil: 0,3 kr/km.

"""


# Årlig forsikringskostnad for elbil og bensinbil
ForElBil = 5000
ForBensinlBil = 7500

# Trafikkforsikringsavgift i året
Trafikkforsikringsavgift = 8.38 * 365

# Drivstoff pris både elbil og bensinbil
DrivStoffEl = (0.2 * 10000)*2
DrivStoffBen = 10000*1

# Bom pris både elbil og bensinbil
BomEl = 0.1*10000
BomBen =0.3*10000

# Samlt utgifter på både elbil og bensinbil
TotaltEl = ForElBil+ Trafikkforsikringsavgift + DrivStoffEl+BomEl
TotaltBen = ForBensinlBil + Trafikkforsikringsavgift + DrivStoffBen + BomBen

# Differansen mellom elbil og bensinbil
Differanse= max(TotaltBen, TotaltEl) - min(TotaltBen, TotaltEl)


print("Med en El-bil vil totale kostnaden på et år være: " + str(TotaltEl) +"kr" + 
      "\n Med en Bensin-Bil vil totale kostnaden på et år være: " + str(TotaltBen)+"kr" +
      "\nDifferansen er: "+ str(Differanse) +"kr")