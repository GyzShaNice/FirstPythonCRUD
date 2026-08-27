from django.shortcuts import render,redirect,get_object_or_404
from users.models import Employe
# Create your views here.
def list_employe(request):
    employe = Employe.objects.all()
    return render(request,'list_employe.html',{'employe':employe})

def ajouter_employe(request):
    if request.method == "POST":
        nom = request.POST.get("nom")
        prenom = request.POST.get("prenom")
        email = request.POST.get("email")
        telephone = request.POST.get("telephone")
        poste = request.POST.get("poste")
        date_embauche = request.POST.get("date_embauche")

        Employe.objects.create(
            nom=nom,
            prenom=prenom,
            email=email,
            telephone=telephone,
            poste=poste,
            date_embauche=date_embauche
        )

        return redirect('list_employe')
    return render(request,'ajout_employe.html')

def modifier_employe(request,id):
    employe = get_object_or_404(Employe,id=id)
    if request.method=="POST":
        employe.nom = request.POST.get("nom")
        employe.prenom = request.POST.get("prenom")
        employe.email = request.POST.get("email")
        employe.telephone = request.POST.get("telephone")
        employe.poste = request.POST.get("poste")
        employe.date_embauche = request.POST.get("date_embauche")

        employe.save()

        return redirect('list_employe')
    return render(request,'modifier_employe.html',{'employe':employe})


def supprimer_employe(request,id):
    employee = get_object_or_404(Employe,id=id)
    if request.method == "POST":
        employee.delete()
        return redirect('list_employe')
    return render(request,"confirmation_sup.html",{'employe':employee})

    
        