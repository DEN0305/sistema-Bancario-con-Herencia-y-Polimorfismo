# Sistema Bancario con Herencia y Polimorfismo

## 📋 Descripción del Proyecto

Sistema bancario completo desarrollado en Python que implementa conceptos avanzados de Programación Orientada a Objetos (POO) incluyendo herencia, polimorfismo, clases abstractas y sobrecarga de operadores para gestionar diferentes tipos de cuentas bancarias.

## 🎯 Características Principales

### Tipos de Cuentas Implementadas

1. **Cuenta de Ahorro**
   - Tasa de interés: 2% anual
   - Sin comisiones de mantenimiento
   - Ideal para guardar dinero a largo plazo
   - Genera intereses mensuales automáticos

2. **Cuenta Corriente**
   - Límite de sobregiro configurable
   - Comisión de mantenimiento: $5,000 mensuales
   - Permite retiros con saldo negativo hasta el límite
   - Control automático de sobregiro usado

3. **Cuenta de Inversión**
   - Rendimiento anual configurable (default 8.5%)
   - Portafolio de acciones integrado
   - Comisión del 0.5% sobre rendimientos
   - Cálculo automático de ganancias mensuales

## 🏗️ Arquitectura del Sistema

### Jerarquía de Clases

```
CuentaBancaria (ABC)
├── CuentaAhorro
├── CuentaCorriente
└── CuentaInversion
```

### Métodos Abstractos

- `calcular_interes()`: Calcula intereses según tipo de cuenta
- `aplicar_comision()`: Aplica comisiones correspondientes

### Operadores Sobrecargados

| Operador | Funcionalidad | Ejemplo |
|----------|--------------|---------|
| `+` | Transferencias entre cuentas | `cuenta1 + (cuenta2, monto)` |
| `>` | Comparar saldos (mayor que) | `cuenta1 > cuenta2` |
| `<` | Comparar saldos (menor que) | `cuenta1 < cuenta2` |
| `==` | Comparar saldos (igualdad) | `cuenta1 == cuenta2` |
| `__str__` | Representación en texto | `print(cuenta)` |

## 🚀 Instalación y Uso

### Requisitos

- Python 3.8 o superior
- Módulos estándar: `abc`, `datetime`, `typing`, `logging`

### Instalación

```bash
# Clonar o descargar los archivos
# No requiere instalación de dependencias externas
```

### Ejecución del Sistema

```bash
# Modo interactivo con menú
python sistema_bancario.py

# Ejecutar pruebas automatizadas
python test_sistema.py
```

## 📊 Sistema de Logs

El sistema genera automáticamente un archivo `transacciones.log` con todas las operaciones:

```
2025-11-14 10:30:15 - INFO - Cuenta creada: 001 - Titular: Juan Pérez
2025-11-14 10:31:22 - INFO - Depósito en 001: $500,000.00
2025-11-14 10:32:45 - INFO - Transferencia: 001 → 002: $300,000.00
```

## 🧪 Pruebas Incluidas

El archivo `test_sistema.py` incluye 10 pruebas completas:

1. ✅ Creación de cuentas
2. ✅ Operaciones básicas (depósitos/retiros)
3. ✅ Transferencias entre cuentas
4. ✅ Comparación de saldos
5. ✅ Intereses y comisiones
6. ✅ Límite de sobregiro
7. ✅ Compra de acciones
8. ✅ Polimorfismo con múltiples cuentas
9. ✅ Manejo de errores
10. ✅ Historial de transacciones

## 📁 Estructura de Archivos

```
sistema_bancario/
├── sistema_bancario.py    # Código principal del sistema
├── test_sistema.py         # Suite de pruebas automatizadas
├── transacciones.log       # Log de todas las operaciones
└── README.md               # Esta documentación
```

## 👨‍💻 Autor

Desarrollador por Diego Enrique Niño Rodriguez.


**Versión:** 1.0  
**Fecha:** Noviembre 2025  
**Lenguaje:** Python 3.8+
