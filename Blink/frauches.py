import parallel

# Constantes da biblioteca
HIGH = "HIGH"
LOW = "LOW"

OUTPUT = "OUTPUT"
INPUT = "INPUT"

_porta = parallel.Parallel()

_estado = 0

def pinMode(pino, modo):
    if modo == OUTPUT:
        _porta.setDataDir(1)
    elif modo == INPUT:
        _porta.setDataDir(0)
    else:
        raise ValueError("Modo inválido.")

def digitalWrite(pino, estado):
    global _estado

    if pino not in [1, 2, 3, 4, 5, 6, 7, 8, 9, 14, 16, 17]:
        raise ValueError("Pino inválido.")
    if estado not in (HIGH, LOW):
        raise ValueError("Estado inválido. Utilize HIGH ou LOW.")
    
    valor = (estado == HIGH)

    if 2<= pino <=9:
        bit = pino - 2
        if valor:
            _estado |= (1 << bit)
        else:
            _estado &= ~(1 << bit)

        _porta.setData(_estado)

    elif pino == 1:
        _porta.setDataStrobe(valor)

    elif pino == 14:
        _porta.setAutoFeed(valor)

    elif pino == 16:
        _porta.setInitOut(valor)

    elif pino == 17:
        _porta.setSelect(valor)

def digitalRead(pino):
    if pino not in [10, 11, 12, 13, 15]:
        raise ValueError("Pino inválido.")

    elif pino == 10:
        valor = not _porta.getInAcknowledge()

    elif pino == 11:
        valor = not _porta.getInBusy()

    elif pino == 12:
        valor = not _porta.getInPaperOut()

    elif pino == 13:
        valor = _porta.getInSelected()

    else:
        valor = not _porta.getInError()

    return HIGH if valor else LOW