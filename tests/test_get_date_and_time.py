import pytest
from user_input import get_date_and_time

# python -m pytest tests/test_get_date_and_time.py -v

@pytest.mark.parametrize(
    "user_input, expected", 
    [
        ("2000-01-01 12:00", "2000-01-01 12:00"),
        ("2000-2-29 12:00", "2000-02-29 12:00"),
        ("2000-1-1 8:5", "2000-01-01 08:05"),
        ("", None)
    ]
)

def test_get_date_and_time_valid(monkeypatch, user_input, expected):

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: user_input
    )

    # Décomposons cette instruction :
    # - "builtins.input" : la fonction native Python que nous souhaitons remplacer.
    # - lambda prompt : une petite fonction anonyme qui accepte le message normalement affiché par input().
    # - "2000-01-01 12:00" : la réponse fictive de notre utilisateur.
    # Ainsi, lorsque get_date_and_time() appellera input(), Python récupérera directement notre date fictive, 
    # sans attendre une saisie au clavier.

    result = get_date_and_time()
    assert result == expected


def test_get_date_and_time_retry(monkeypatch, capsys):

    responses = iter([
        "patate",
        "01/01/2000 12:00",
        "2000-02-30 12:00",
        "2000-01-01 25:00",
        "1900-02-29 12:00",
        "2000-01-01 12:00"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(responses) 
        # À chaque appel à input(), notre lambda sera exécutée et renverra une nouvelle réponse.
    )

    result = get_date_and_time()

    # Il faut distinguer les saisies de l'utilisateur et la valeur renvoyée par get_date_and_time().
    # Notre fonction possède une boucle while qui continue tant que la saisie est invalide.
    # Les cinq premières saisies provoquent l'affichage de "Saisie invalide.", mais ne renvoient aucune valeur et ne 
    # mettent pas fin à la fonction.
    # La sixième déclenche le return.
    # Tu n'as donc besoin que de :
    # result = get_date_and_time()
    # assert result == "2000-01-01 12:00"
    
    captured = capsys.readouterr()
    # captured possède deux attributs :
    # - captured.out : le contenu de la sortie standard (stdout), notamment les messages affichés par print().
    # - captured.err : le contenu de la sortie d'erreur (stderr).

    assert result == "2000-01-01 12:00"
    assert captured.out.count("Saisie invalide.") == 5

    