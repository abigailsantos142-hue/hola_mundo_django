from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
zodiac = {
    "aries":       "Aries... próximamente",
    "tauro":       "Tauro... próximamente",
    "geminis":     "Géminis... próximamente",
    "cancer":      "Cáncer... próximamente",
    "leo":         "Leo... próximamente",
    "virgo":       "Virgo... próximamente",
    "libra":       "Libra... próximamente",
    "escorpio":    "Escorpio... próximamente",
    "sagitario":   "Sagitario... próximamente",
    "capricornio": "Capricornio... próximamente",
    "acuario":     "Acuario... próximamente",
    "piscis":      "Piscis... próximamente",
    "ofiuco":      "Ofiuco... próximamente",

}

# Create your views here.
def index (request) :
    
    
    
    signos = list(zodiac.keys())

    return render(request,'zodiac/index.html',{
        "mensaje": "Hola desde view",
        "mensaje2": "Este es otro mensaje",
        "signos": signos
    })    

def get_by_name(request, name) :
    try :
        
        signo_text = zodiac[name]
        print(signo_text)
        return render(
            request, "zodiac/signo.html",
            {
                "signo": name,
                "signo_text" : signo_text,
            })
    except:
        return HttpResponseNotFound("No encontré el signo: " + name)
     
