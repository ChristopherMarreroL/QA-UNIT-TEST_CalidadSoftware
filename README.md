# Pruebas Unitarias - Aseguramiento de Calidad de Software

## Casos de uso cubiertos
### 1) Login (UC-Login)
- Credenciales correctas → SUCCESS
- Campos vacíos → EMPTY_CREDENTIALS
- Usuario inválido → INVALID_USER
- Contraseña inválida → INVALID_PASSWORD

### 2) Transferencia (UC-Transfer)
- Transferencia válida → TRANSFER_SUCCESS
- Monto inválido (<=0) → INVALID_AMOUNT
- Fondos insuficientes → INSUFFICIENT_FUNDS

## Cómo ejecutar las pruebas
1. Instalar pytest:
   `pip install pytest`
2. Ejecutar:
   `pytest -q`
