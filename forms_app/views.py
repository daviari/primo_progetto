from django.shortcuts import get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required

from django.shortcuts import render, HttpResponse
from .forms import FormContatto, Contatto

#Create your views here.

def contatti(request):
    #Se la richiesta è di tipo POST, allora possiamo processare i dati
    if request.method =="POST":
        #Cretano l'istanza del form e la popoliamo con i dati della POST request processo di "binding")
        form = FormContatto(request.POST)

        #is valsd() controlla se il form inserito è valido:
        if form.is_valid():
            #a questo punto possiamo usare i dats validii
            #tenere a mente che cleaned datal nome dato" ci permette di accedere ai dati validati e convertiti in tipi standard di Python
            print("Il Form é Valido!")
            print("Salvo il contatto nel database")
            nuovo_contatto = form.save()
            print("new_post: ", nuovo_contatto)
            print(nuovo_contatto.nome)
            print(nuovo_contatto.cognome)
            print(nuovo_contatto.email)
            print(nuovo_contatto.contenuto)
            

            #rangrazio L'utente per averci contattato valendo possiamo effettuare un redirect a una pagina specifica
            return HttpResponse("<h1>Grazie per averci contattato!</h1>")
#Se la richiesta HTTP usa il metodo GET qualsiasi altro metodo, allora creo il form di default vuoto
    else:
        form = FormContatto()
    #arriviamo a questo punto se si tratta della prima volta che la pagina viene richiestalcon metodo GET), o se il forn non è valido e ha errori
    context = {"form": form}
    return render(request, "forms_app/contatto.html", context)

def lista_contatti(request):
    contatti = Contatto.objects.all()

    context = {"contatti": contatti}
    return render(request, "forms_app/lista_contatti.html", context)

"""
@login_required
è un decorator utilizzato per proteggere le views e garantire che solo gli utenti autenticati possano utilizzarla.
I decorator consentono di modificare il comportamento di una funzione o di una classe senza modificarne il codice interno.
In questo caso aggiunge la funzionalità aggiuntiva di permettere la modifica solo ad un utente loggato
"""
@login_required(login_url="/accounts/login")
def modifica_contatto(request, pk):
    # preleva dal database l'oggetto la cui chiave primaria è passata come parametro
    contatto = get_object_or_404(Contatto, id=pk)
    """
    Se l'oggetto non viene trovato, get_object_or_404 restituisce una pagina di errore HTTP 404 (pagina non trovata).
    """
    """
    In Django, ci sono principalmente due tipi di richieste HTTP che una view può gestire: GET e POST.
    Le richieste GET sono utilizzate per recuperare dati dal server,
    mentre le richieste POST sono utilizzate per inviare dati al server,
    ad esempio quando si invia un modulo HTML come in questo caso.
    """
    if request.method == "GET": #prima chiamata get per caricare il form
        form = FormContatto(instance=contatto) #al costruttore del form passo il contatto prelevato dal db
    if request.method == "POST": #seconda chiamata post per modificare il contatto
        form = FormContatto(request.POST, instance=contatto) #ora passo oltre al contatto prelevato dal db anche i dati modificati
        if form.is_valid():
            form.save()
            return redirect('forms_app:lista_contatti') # url che reindirizza alla pagina lista_contatti.html

    context={'form': form, 'contatto': contatto}
    return render(request, 'modifica_contatto.html', context)

#decoratore che permette di cancellare il contatto solo ad un utente admin
@staff_member_required(login_url="/accounts/login")
def elimina_contatto(request, pk):
    contatto = get_object_or_404(Contatto, id=pk)
    if request.method == "POST": # vuol dire che l'utente ha inviato il form che conferma l'eliminazione
        contatto.delete() #elimina il contatto dal database
        return redirect('forms_app:lista_contatti')
    context= {'contatto': contatto}
    return render(request, 'elimina_contatto.html',context)