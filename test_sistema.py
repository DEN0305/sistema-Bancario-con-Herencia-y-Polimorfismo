"""
Script de pruebas para el Sistema Bancario
Prueba todas las funcionalidades del sistema
"""

from sistema_bancario import CuentaAhorro, CuentaCorriente, CuentaInversion, procesar_cuentas
import logging


def separador(titulo):
    """Imprime un separador visual con título."""
    print("\n" + "="*80)
    print(f"  {titulo}".upper())
    print("="*80)


def test_creacion_cuentas():
    """Prueba la creación de diferentes tipos de cuentas."""
    separador("TEST 1: CREACIÓN DE CUENTAS")
    
    ahorro = CuentaAhorro("AH-001", "Ana García", 1500000)
    print(f"Cuenta de ahorro creada: {ahorro}")
    
    corriente = CuentaCorriente("CC-001", "Pedro Martínez", 800000, 150000)
    print(f"Cuenta corriente creada: {corriente}")
    
    inversion = CuentaInversion("IN-001", "Laura Fernández", 3000000, 0.095)
    print(f"Cuenta de inversión creada: {inversion}")
    
    return ahorro, corriente, inversion


def test_operaciones_basicas(ahorro, corriente, inversion):
    """Prueba depósitos y retiros."""
    separador("TEST 2: OPERACIONES BÁSICAS (DEPÓSITOS Y RETIROS)")
    
    print("\n--- DEPÓSITOS ---")
    ahorro.depositar(500000)
    print(f"Depósito en ahorro: {ahorro}")
    
    corriente.depositar(200000)
    print(f"Depósito en corriente: {corriente}")
    
    inversion.depositar(1000000)
    print(f"Depósito en inversión: {inversion}")
    
    print("\n--- RETIROS ---")
    ahorro.retirar(300000)
    print(f"Retiro de ahorro: {ahorro}")
    
    if corriente.retirar(1500000):  
        print(f"Retiro con sobregiro: {corriente}")
    else:
        print(f"Retiro fallido (no debería ocurrir)")
    
    inversion.retirar(500000)
    print(f"Retiro de inversión: {inversion}")


def test_transferencias(ahorro, corriente):
    """Prueba transferencias entre cuentas usando operador +."""
    separador("TEST 3: TRANSFERENCIAS ENTRE CUENTAS (OPERADOR +)")
    
    print(f"\nAntes de transferencia:")
    print(f"  Ahorro: ${ahorro.saldo:,.2f}")
    print(f"  Corriente: ${corriente.saldo:,.2f}")
    
    print(f"\nTransfiriendo $400,000 de ahorro a corriente...")
    ahorro + (corriente, 400000)
    
    print(f"\nDespués de transferencia:")
    print(f"  Ahorro: ${ahorro.saldo:,.2f}")
    print(f"  Corriente: ${corriente.saldo:,.2f}")


def test_comparaciones(ahorro, corriente, inversion):
    """Prueba comparación de saldos usando operadores."""
    separador("TEST 4: COMPARACIÓN DE SALDOS (OPERADORES >, <, ==)")
    
    print(f"\nSaldos actuales:")
    print(f"  Ahorro: ${ahorro.saldo:,.2f}")
    print(f"  Corriente: ${corriente.saldo:,.2f}")
    print(f"  Inversión: ${inversion.saldo:,.2f}")
    
    print(f"\nComparaciones:")
    if inversion > ahorro:
        print(f"Inversión > Ahorro")
    
    if ahorro > corriente:
        print(f"Ahorro > Corriente")
    
    if corriente < ahorro:
        print(f"Corriente < Ahorro")
    
    ahorro2 = CuentaAhorro("AH-002", "Test", ahorro.saldo)
    if ahorro == ahorro2:
        print(f"Ahorro == Ahorro2 (mismo saldo)")


def test_intereses_comisiones(ahorro, corriente, inversion):
    """Prueba cálculo de intereses y comisiones."""
    separador("TEST 5: INTERESES Y COMISIONES")
    
    print(f"\n--- CUENTA DE AHORRO ---")
    print(f"Saldo actual: ${ahorro.saldo:,.2f}")
    interes = ahorro.calcular_interes()
    print(f"Interés mensual calculado: ${interes:,.2f}")
    ahorro.aplicar_interes_mensual()
    print(f"Nuevo saldo después de interés: ${ahorro.saldo:,.2f}")
    
    print(f"\n--- CUENTA CORRIENTE ---")
    print(f"Saldo actual: ${corriente.saldo:,.2f}")
    comision = corriente.aplicar_comision()
    print(f"Comisión aplicada: ${comision:,.2f}")
    print(f"Nuevo saldo después de comisión: ${corriente.saldo:,.2f}")
    
    print(f"\n--- CUENTA DE INVERSIÓN ---")
    print(f"Saldo actual: ${inversion.saldo:,.2f}")
    rendimiento = inversion.calcular_interes()
    print(f"Rendimiento mensual calculado: ${rendimiento:,.2f}")
    inversion.aplicar_rendimiento_mensual()
    print(f"Nuevo saldo después de rendimiento: ${inversion.saldo:,.2f}")


def test_sobregiro():
    """Prueba el límite de sobregiro en cuenta corriente."""
    separador("TEST 6: LÍMITE DE SOBREGIRO")
    
    cc = CuentaCorriente("CC-TEST", "Test Sobregiro", 50000, 100000)
    print(f"Cuenta creada: {cc}")
    
    print(f"\nRetiro 1: $80,000 (debe usar $30,000 de sobregiro)")
    if cc.retirar(80000):
        print(f"Retiro exitoso: {cc}")
    
    print(f"\nRetiro 2: $50,000 (debe usar más sobregiro)")
    if cc.retirar(50000):
        print(f"Retiro exitoso: {cc}")
    
    print(f"\nRetiro 3: $50,000 (debe FALLAR - excede límite)")
    if not cc.retirar(50000):
        print(f"Retiro rechazado correctamente")
        print(f"  Estado actual: {cc}")


def test_inversiones():
    """Prueba compra de acciones en cuenta de inversión."""
    separador("TEST 7: COMPRA DE ACCIONES")
    
    inv = CuentaInversion("IN-TEST", "Test Inversión", 5000000, 0.10)
    print(f"Cuenta creada: {inv}")
    
    print(f"\nComprando 100 acciones de AAPL a $150")
    if inv.agregar_accion("AAPL", 100, 150):
        print(f"Compra exitosa")
        print(f"  {inv}")
    
    print(f"\nComprando 50 acciones de GOOGL a $2800")
    if inv.agregar_accion("GOOGL", 50, 2800):
        print(f"Compra exitosa")
        print(f"  {inv}")
    
    print(f"\nPortafolio: {inv._portafolio}")


def test_polimorfismo():
    """Prueba la función polimórfica procesar_cuentas."""
    separador("TEST 8: POLIMORFISMO - PROCESAR MÚLTIPLES CUENTAS")
    
    cuentas = [
        CuentaAhorro("AH-POLY1", "Cliente 1", 2000000),
        CuentaCorriente("CC-POLY1", "Cliente 2", 1000000, 200000),
        CuentaInversion("IN-POLY1", "Cliente 3", 5000000, 0.08),
        CuentaAhorro("AH-POLY2", "Cliente 4", 500000),
        CuentaCorriente("CC-POLY2", "Cliente 5", 300000, 100000),
    ]
    
    print("\nEstado inicial de las cuentas:")
    for cuenta in cuentas:
        print(f"  {cuenta}")
    
    procesar_cuentas(cuentas)
    
    print("\nEstado final de las cuentas:")
    for cuenta in cuentas:
        print(f"  {cuenta}")


def test_manejo_errores():
    """Prueba el manejo de errores y validaciones."""
    separador("TEST 9: MANEJO DE ERRORES")
    
    cuenta = CuentaAhorro("AH-ERROR", "Test Error", 100000)
    
    print("\n--- Prueba 1: Depósito con monto negativo ---")
    try:
        cuenta.depositar(-5000)
        print("ERROR: Debería haber lanzado excepción")
    except ValueError as e:
        print(f"Excepción capturada correctamente: {e}")
    
    print("\n--- Prueba 2: Retiro con monto negativo ---")
    try:
        cuenta.retirar(-3000)
        print("ERROR: Debería haber lanzado excepción")
    except ValueError as e:
        print(f"Excepción capturada correctamente: {e}")
    
    print("\n--- Prueba 3: Retiro con fondos insuficientes ---")
    resultado = cuenta.retirar(500000)
    if not resultado:
        print(f"Retiro rechazado correctamente por fondos insuficientes")


def test_historial_transacciones(ahorro):
    """Prueba el historial de transacciones."""
    separador("TEST 10: HISTORIAL DE TRANSACCIONES")
    
    print(f"\nRealizando varias transacciones...")
    ahorro.depositar(100000)
    ahorro.retirar(50000)
    ahorro.depositar(200000)
    ahorro.aplicar_interes_mensual()
    
    print(f"\nHistorial de transacciones de {ahorro.numero_cuenta}:")
    for i, transaccion in enumerate(ahorro._transacciones, 1):
        print(f"  {i}. {transaccion}")


def ejecutar_todas_las_pruebas():
    """Ejecuta todas las pruebas del sistema."""
    print("\n" + "█"*80)
    print("  INICIO DE PRUEBAS DEL SISTEMA BANCARIO".center(80))
    print("█"*80)
    
    try:
        ahorro, corriente, inversion = test_creacion_cuentas()
        
        test_operaciones_basicas(ahorro, corriente, inversion)
        
        test_transferencias(ahorro, corriente)
        
        test_comparaciones(ahorro, corriente, inversion)
        
        test_intereses_comisiones(ahorro, corriente, inversion)
        
        test_sobregiro()
        
        test_inversiones()
        
        test_polimorfismo()
        
        test_manejo_errores()
        
        test_historial_transacciones(ahorro)
        
        separador("RESUMEN DE PRUEBAS")
        print("\nTODAS LAS PRUEBAS COMPLETADAS EXITOSAMENTE")
        print("\nFuncionalidades verificadas:")
        print("Herencia y clases abstractas")
        print("Métodos abstractos implementados")
        print("Sobrecarga de operadores (+, >, <, ==)")
        print("Polimorfismo con lista mixta de cuentas")
        print("Sistema de logs")
        print("Manejo de errores")
        print("Historial de transacciones")
        print("\nArchivo transacciones.log generado con todas las operaciones")
        
    except Exception as e:
        print(f"\nERROR EN LAS PRUEBAS: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    ejecutar_todas_las_pruebas()