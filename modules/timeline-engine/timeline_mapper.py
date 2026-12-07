"""VideoStudio AI - Standalone Timeline Engine."""

import math

EPS = 1e-8

def numero(valor, nome):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"Valor numerico invalido: {nome}")

    valor = float(valor)

    if not math.isfinite(valor):
        raise ValueError(f"Valor nao finito: {nome}")

    return valor


def construir_ranges(cortes_json, fps, total_quadros):
    cortes = []

    for indice, corte in enumerate(cortes_json, start=1):
        inicio = numero(corte["startSeconds"], "startSeconds")
        fim = numero(corte["endSeconds"], "endSeconds")

        inicio_frame = math.ceil(inicio * fps - EPS)
        fim_frame = math.floor(fim * fps + EPS)

        if fim_frame <= inicio_frame:
            continue

        cortes.append({
            "startFrame": inicio_frame,
            "endFrame": fim_frame,
            "index": indice
        })

    cortes.sort(key=lambda item: item["startFrame"])

    ranges = []
    cursor_original = 0
    cursor_timeline = 0

    for corte in cortes:
        inicio = corte["startFrame"]
        fim = corte["endFrame"]

        if inicio < cursor_original or fim > total_quadros:
            raise ValueError(
                "Cortes sobrepostos ou fora do video original. "
                f"Corte {corte['index']}: {inicio}-{fim}; "
                f"cursor atual: {cursor_original}; "
                f"total: {total_quadros}."
            )

        if inicio > cursor_original:
            duracao = inicio - cursor_original

            ranges.append({
                "sourceStartFrame": cursor_original,
                "durationInFrames": duracao,
                "timelineStartFrame": cursor_timeline
            })

            cursor_timeline += duracao

        cursor_original = fim

    if cursor_original < total_quadros:
        duracao = total_quadros - cursor_original

        ranges.append({
            "sourceStartFrame": cursor_original,
            "durationInFrames": duracao,
            "timelineStartFrame": cursor_timeline
        })

        cursor_timeline += duracao

    if not ranges or cursor_timeline <= 0:
        raise ValueError("Nenhum trecho preservado para montagem.")

    return cortes, ranges, cursor_timeline


def mapear_evento(evento, ranges, fps, total_quadros):
    identificador = evento.get("id")

    if not isinstance(identificador, str) or not identificador.strip():
        raise ValueError("Todo evento precisa ter um id valido.")

    inicio_ms = evento.get("startMs", evento.get("inicio_ms"))
    fim_ms = evento.get("endMs", evento.get("fim_ms"))

    inicio_ms = numero(inicio_ms, f"{identificador}.startMs")
    fim_ms = numero(fim_ms, f"{identificador}.endMs")

    if fim_ms <= inicio_ms:
        raise ValueError(
            f"Evento {identificador}: fim deve ser maior que inicio."
        )

    quadro_inicio_solicitado = math.ceil(
        inicio_ms * fps / 1000 - EPS
    )
    quadro_fim_solicitado = math.ceil(
        fim_ms * fps / 1000 - EPS
    )

    quadro_inicio = max(
        0, min(total_quadros, quadro_inicio_solicitado)
    )
    quadro_fim = max(
        0, min(total_quadros, quadro_fim_solicitado)
    )

    fragmentos = []

    if quadro_fim > quadro_inicio:
        for faixa in ranges:
            faixa_inicio = faixa["sourceStartFrame"]
            faixa_fim = faixa_inicio + faixa["durationInFrames"]

            sobreposicao_inicio = max(quadro_inicio, faixa_inicio)
            sobreposicao_fim = min(quadro_fim, faixa_fim)

            if sobreposicao_fim <= sobreposicao_inicio:
                continue

            timeline_inicio = (
                faixa["timelineStartFrame"]
                + sobreposicao_inicio
                - faixa_inicio
            )

            timeline_fim = (
                timeline_inicio
                + sobreposicao_fim
                - sobreposicao_inicio
            )

            fragmentos.append({
                "sourceStartFrame": sobreposicao_inicio,
                "sourceEndFrameExclusive": sobreposicao_fim,
                "timelineStartFrame": timeline_inicio,
                "timelineEndFrameExclusive": timeline_fim,
                "timelineStartMs": round(
                    timeline_inicio / fps * 1000, 3
                ),
                "timelineEndMs": round(
                    timeline_fim / fps * 1000, 3
                )
            })

    quadros_solicitados = max(0, quadro_fim - quadro_inicio)

    quadros_preservados = sum(
        item["sourceEndFrameExclusive"]
        - item["sourceStartFrame"]
        for item in fragmentos
    )

    if quadros_preservados == 0:
        status = "removed_by_cuts"
    elif quadros_preservados < quadros_solicitados:
        status = "partially_removed_by_cuts"
    else:
        status = "mapped"

    resultado = dict(evento)

    resultado["mapping"] = {
        "status": status,
        "sourceStartFrame": quadro_inicio,
        "sourceEndFrameExclusive": quadro_fim,
        "requestedFrames": quadros_solicitados,
        "preservedFrames": quadros_preservados,
        "fragmentCount": len(fragmentos),
        "fragments": fragmentos
    }

    return resultado
