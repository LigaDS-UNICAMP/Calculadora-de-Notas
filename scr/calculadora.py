def calcular_notas(avaliacoes: list, criterios: dict) -> dict:
    """
    Calcula média atual e notas necessárias nas avaliações pendentes.
    Retorna dict com: media_atual, media_necessaria, peso_restante,
                      status, notas_necessarias, nota_minima_aprovacao, cenarios.
    """
    nota_minima = criterios.get("nota_minima_aprovacao") or 6.0

    peso_total = sum(a["peso"] for a in avaliacoes)
    if peso_total <= 0:
        peso_total = 1.0

    realizadas = [a for a in avaliacoes if not a["pendente"]]
    pendentes = [a for a in avaliacoes if a["pendente"]]

    soma_realizada = sum(a["nota"] * a["peso"] for a in realizadas)
    peso_restante = sum(a["peso"] for a in pendentes)

    media_atual = soma_realizada / peso_total

    if peso_restante > 0:
        # Nota média necessária em cada prova pendente (trava em 0.0 se for negativo)
        calculo_media = (nota_minima * peso_total - soma_realizada) / peso_restante
        media_necessaria = max(0.0, calculo_media)
    else:
        media_necessaria = None

    # Nota mínima por avaliação pendente (igual para todas, cenário realista)
    notas_necessarias = []
    if media_necessaria is not None:
        for a in pendentes:
            notas_necessarias.append({
                "nome": a["nome"],
                "nota_minima": max(0.0, min(round(media_necessaria, 2), a["nota_maxima"])),
            })

    # --- Cenários ---
    melhor = (
        (soma_realizada + sum(a["nota_maxima"] * a["peso"] for a in pendentes)) / peso_total
    )

    if pendentes and media_necessaria is not None:
        nota_realista = max(0.0, min(media_necessaria, max(a["nota_maxima"] for a in pendentes)))
    else:
        nota_realista = 0.0
    realista = (soma_realizada + sum(nota_realista * a["peso"] for a in pendentes)) / peso_total

    # Pior caso: tirar zero em todas as avaliações pendentes
    pior = media_atual

    # --- Status ---
    if peso_restante == 0:
        # Se não há mais provas, basta checar se a média final atingiu o mínimo
        if media_atual >= nota_minima:
            status = "APROVADO"
        else:
            status = "REPROVADO"
    elif media_necessaria <= 0:
        # Ainda há provas, mas a nota acumulada já garante a aprovação
        status = "APROVADO"
    elif melhor < nota_minima:
        # Mesmo tirando nota máxima em tudo que falta, não atinge o mínimo
        status = "REPROVADO"
    else:
        # O jogo ainda está rolando e depende das próximas notas
        status = "ATENCAO"

    return {
        "media_atual": round(media_atual, 2),
        "media_necessaria": round(media_necessaria, 2) if media_necessaria is not None else None,
        "peso_restante": round(peso_restante, 2),
        "status": status,
        "notas_necessarias": notas_necessarias,
        "nota_minima_aprovacao": nota_minima,
        "cenarios": {
            "melhor": round(melhor, 2),
            "realista": round(realista, 2),
            "pior": round(pior, 2),
        },
    }
