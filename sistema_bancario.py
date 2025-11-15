"""
Sistema Bancario con Herencia y Polimorfismo
"""

from abc import ABC, abstractmethod
from datetime import datetime
from typing import List
import logging

logging.basicConfig(
    filename='transacciones.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)


class CuentaBancaria(ABC):
    """
    Clase abstracta base para todas las cuentas bancarias.
    Define la interfaz común que deben implementar todas las cuentas.
    """
    
    def __init__(self, numero_cuenta: str, titular: str, saldo_inicial: float = 0):
        """
        Inicializa una cuenta bancaria.
        """
        self._numero_cuenta = numero_cuenta
        self._titular = titular
        self._saldo = saldo_inicial
        self._transacciones = []
        logging.info(f"Cuenta creada: {numero_cuenta} - Titular: {titular} - Saldo inicial: ${saldo_inicial:,.2f}")
    
    @property
    def numero_cuenta(self):
        return self._numero_cuenta
    
    @property
    def titular(self):
        return self._titular
    
    @property
    def saldo(self):
        return self._saldo
    
    def depositar(self, monto: float):
        """Deposita dinero en la cuenta."""
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")
        
        self._saldo += monto
        self._transacciones.append(f"Depósito: +${monto:,.2f}")
        logging.info(f"Depósito en {self._numero_cuenta}: ${monto:,.2f} - Nuevo saldo: ${self._saldo:,.2f}")
        return True
    
    def retirar(self, monto: float):
        """Retira dinero de la cuenta."""
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")
        
        if self._saldo >= monto:
            self._saldo -= monto
            self._transacciones.append(f"Retiro: -${monto:,.2f}")
            logging.info(f"Retiro de {self._numero_cuenta}: ${monto:,.2f} - Nuevo saldo: ${self._saldo:,.2f}")
            return True
        else:
            logging.warning(f"Intento de retiro fallido en {self._numero_cuenta}: Fondos insuficientes")
            return False
    
    @abstractmethod
    def calcular_interes(self) -> float:
        """Método abstracto para calcular intereses según el tipo de cuenta."""
        pass
    
    @abstractmethod
    def aplicar_comision(self) -> float:
        """Método abstracto para aplicar comisiones según el tipo de cuenta."""
        pass
    
    def __add__(self, otra_cuenta):
        """
        Sobrecarga del operador + para realizar transferencias.
        Uso: cuenta1 + (cuenta2, monto)
        """
        if isinstance(otra_cuenta, tuple):
            destino, monto = otra_cuenta
            if isinstance(destino, CuentaBancaria):
                if self.retirar(monto):
                    destino.depositar(monto)
                    logging.info(f"Transferencia: {self._numero_cuenta} → {destino._numero_cuenta}: ${monto:,.2f}")
                    print(f"Transferencia exitosa de ${monto:,.2f}")
                    return True
                else:
                    print(f"Transferencia fallida: Fondos insuficientes")
                    return False
        return NotImplemented
    
    def __gt__(self, otra_cuenta):
        """Compara si esta cuenta tiene mayor saldo que otra."""
        if isinstance(otra_cuenta, CuentaBancaria):
            return self._saldo > otra_cuenta._saldo
        return NotImplemented
    
    def __lt__(self, otra_cuenta):
        """Compara si esta cuenta tiene menor saldo que otra."""
        if isinstance(otra_cuenta, CuentaBancaria):
            return self._saldo < otra_cuenta._saldo
        return NotImplemented
    
    def __eq__(self, otra_cuenta):
        """Compara si dos cuentas tienen el mismo saldo."""
        if isinstance(otra_cuenta, CuentaBancaria):
            return self._saldo == otra_cuenta._saldo
        return NotImplemented
    
    def __str__(self):
        """Representación en string del estado de la cuenta."""
        return f"{self.__class__.__name__}-{self._numero_cuenta}: Titular: {self._titular}, Saldo: ${self._saldo:,.2f}"


class CuentaAhorro(CuentaBancaria):
    
    TASA_INTERES_ANUAL = 0.02  
    
    def __init__(self, numero_cuenta: str, titular: str, saldo_inicial: float = 0):
        super().__init__(numero_cuenta, titular, saldo_inicial)
        self._interes_acumulado = 0
    
    def calcular_interes(self) -> float:
        """Calcula el interés mensual (2% anual / 12 meses)."""
        interes_mensual = self._saldo * (self.TASA_INTERES_ANUAL / 12)
        return interes_mensual
    
    def aplicar_comision(self) -> float:
        """Las cuentas de ahorro no tienen comisión."""
        return 0
    
    def aplicar_interes_mensual(self):
        """Aplica el interés mensual a la cuenta."""
        interes = self.calcular_interes()
        self._saldo += interes
        self._interes_acumulado += interes
        self._transacciones.append(f"Interés aplicado: +${interes:,.2f}")
        logging.info(f"Interés aplicado a {self._numero_cuenta}: ${interes:,.2f}")
        return interes
    
    def __str__(self):
        return f"CuentaAhorro-{self._numero_cuenta}: Saldo: ${self._saldo:,.2f} (Interés: 2% anual, Acumulado: ${self._interes_acumulado:,.2f})"


class CuentaCorriente(CuentaBancaria):
    """
    Cuenta corriente con límite de sobregiro y comisión por mantenimiento.
    Permite retirar más dinero del disponible hasta cierto límite.
    """
    
    COMISION_MANTENIMIENTO = 5000  
    
    def __init__(self, numero_cuenta: str, titular: str, saldo_inicial: float = 0, limite_sobregiro: float = 100000):
        super().__init__(numero_cuenta, titular, saldo_inicial)
        self._limite_sobregiro = limite_sobregiro
        self._sobregiro_usado = 0
    
    def retirar(self, monto: float):
        """Retira dinero permitiendo sobregiro hasta el límite establecido."""
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")
        
        saldo_disponible = self._saldo + self._limite_sobregiro
        
        if saldo_disponible >= monto:
            self._saldo -= monto
            
            if self._saldo < 0:
                self._sobregiro_usado = abs(self._saldo)
            else:
                self._sobregiro_usado = 0
            
            self._transacciones.append(f"Retiro: -${monto:,.2f}")
            logging.info(f"Retiro de {self._numero_cuenta}: ${monto:,.2f} - Saldo: ${self._saldo:,.2f} - Sobregiro: ${self._sobregiro_usado:,.2f}")
            return True
        else:
            logging.warning(f"Retiro fallido en {self._numero_cuenta}: Excede límite de sobregiro")
            return False
    
    def calcular_interes(self) -> float:
        """Las cuentas corrientes no generan intereses."""
        return 0
    
    def aplicar_comision(self) -> float:
        """Aplica la comisión mensual de mantenimiento."""
        self._saldo -= self.COMISION_MANTENIMIENTO
        self._transacciones.append(f"Comisión mantenimiento: -${self.COMISION_MANTENIMIENTO:,.2f}")
        logging.info(f"Comisión aplicada a {self._numero_cuenta}: ${self.COMISION_MANTENIMIENTO:,.2f}")
        return self.COMISION_MANTENIMIENTO
    
    def __str__(self):
        if self._sobregiro_usado > 0:
            return f"CuentaCorriente-{self._numero_cuenta}: Saldo: ${self._saldo:,.2f} (Sobregiro usado: ${self._sobregiro_usado:,.2f}/${self._limite_sobregiro:,.2f})"
        else:
            return f"CuentaCorriente-{self._numero_cuenta}: Saldo: ${self._saldo:,.2f} (Límite sobregiro: ${self._limite_sobregiro:,.2f})"


class CuentaInversion(CuentaBancaria):
    """
    Cuenta de inversión con portafolio de acciones y rendimientos variables.
    Calcula rendimientos basados en el desempeño del portafolio.
    """
    
    def __init__(self, numero_cuenta: str, titular: str, saldo_inicial: float = 0, rendimiento_anual: float = 0.085):
        super().__init__(numero_cuenta, titular, saldo_inicial)
        self._rendimiento_anual = rendimiento_anual  
        self._portafolio = {}
        self._rendimiento_acumulado = 0
    
    def agregar_accion(self, simbolo: str, cantidad: int, precio: float):
        """Agrega acciones al portafolio."""
        if simbolo in self._portafolio:
            self._portafolio[simbolo]['cantidad'] += cantidad
        else:
            self._portafolio[simbolo] = {'cantidad': cantidad, 'precio_compra': precio}
        
        costo_total = cantidad * precio
        if self.retirar(costo_total):
            logging.info(f"Compra de acciones en {self._numero_cuenta}: {cantidad} {simbolo} a ${precio:,.2f}")
            return True
        return False
    
    def calcular_interes(self) -> float:
        """Calcula el rendimiento mensual basado en el rendimiento anual."""
        rendimiento_mensual = self._saldo * (self._rendimiento_anual / 12)
        return rendimiento_mensual
    
    def aplicar_comision(self) -> float:
        """Las cuentas de inversión tienen comisión del 0.5% sobre rendimientos."""
        rendimiento = self.calcular_interes()
        comision = rendimiento * 0.005
        return comision
    
    def aplicar_rendimiento_mensual(self):
        """Aplica el rendimiento mensual menos comisiones."""
        rendimiento = self.calcular_interes()
        comision = self.aplicar_comision()
        rendimiento_neto = rendimiento - comision
        
        self._saldo += rendimiento_neto
        self._rendimiento_acumulado += rendimiento_neto
        self._transacciones.append(f"Rendimiento aplicado: +${rendimiento_neto:,.2f}")
        logging.info(f"Rendimiento aplicado a {self._numero_cuenta}: ${rendimiento_neto:,.2f}")
        return rendimiento_neto
    
    def __str__(self):
        porcentaje = self._rendimiento_anual * 100
        return f"CuentaInversion-{self._numero_cuenta}: Saldo: ${self._saldo:,.2f} (Rendimiento: {porcentaje:.1f}% anual, Acumulado: ${self._rendimiento_acumulado:,.2f})"


def procesar_cuentas(cuentas: List[CuentaBancaria]):
    """
    Función polimórfica que procesa operaciones mensuales en una lista de cuentas.
    Aplica intereses, comisiones y rendimientos según el tipo de cuenta.
    
    Args:
        cuentas: Lista de objetos CuentaBancaria (de cualquier tipo)
    """
    print("\n" + "="*70)
    print("PROCESAMIENTO MENSUAL DE CUENTAS".center(70))
    print("="*70)
    
    for cuenta in cuentas:
        print(f"\nProcesando: {cuenta._numero_cuenta} ({cuenta.__class__.__name__})")
        print(f"Saldo inicial: ${cuenta._saldo:,.2f}")
        
        interes = cuenta.calcular_interes()
        comision = cuenta.aplicar_comision()
        
        if isinstance(cuenta, CuentaAhorro):
            cuenta.aplicar_interes_mensual()
            print(f"  ✓ Interés aplicado: +${interes:,.2f}")
        
        elif isinstance(cuenta, CuentaInversion):
            cuenta.aplicar_rendimiento_mensual()
            print(f"Rendimiento aplicado: +${interes:,.2f}")
            print(f"Comisión cobrada: -${comision:,.2f}")
        
        elif isinstance(cuenta, CuentaCorriente):
            print(f"Comisión aplicada: -${comision:,.2f}")
        
        print(f"Saldo final: ${cuenta._saldo:,.2f}")
        print("-" * 70)
    
    print("\nProcesamiento mensual completado")
    logging.info("Procesamiento mensual completado para todas las cuentas")


def mostrar_menu():
    """Muestra el menú principal del sistema."""
    print("\n" + "="*70)
    print("SISTEMA BANCARIO - MENÚ PRINCIPAL".center(70))
    print("="*70)
    print("1.  Crear cuenta de ahorro")
    print("2.  Crear cuenta corriente")
    print("3.  Crear cuenta de inversión")
    print("4.  Depositar dinero")
    print("5.  Retirar dinero")
    print("6.  Transferir entre cuentas")
    print("7.  Comparar saldos de cuentas")
    print("8.  Mostrar estado de todas las cuentas")
    print("9.  Procesar operaciones mensuales")
    print("10. Mostrar historial de transacciones")
    print("11. Comprar acciones (cuenta inversión)")
    print("0.  Salir")
    print("="*70)


def main():
    """Función principal con menú interactivo."""
    cuentas = {}
    
    print("\n" + "★"*70)
    print("BIENVENIDO AL SISTEMA BANCARIO".center(70))
    print("★"*70)
    
    cuentas['001'] = CuentaAhorro('001', 'Juan Pérez', 1000000)
    cuentas['002'] = CuentaCorriente('002', 'María González', 500000, 200000)
    cuentas['003'] = CuentaInversion('003', 'Carlos Rodríguez', 5000000, 0.085)
    
    while True:
        mostrar_menu()
        
        try:
            opcion = input("\nSeleccione una opción: ").strip()
            
            if opcion == '0':
                print("\n¡Gracias por usar el Sistema Bancario!")
                logging.info("Sistema cerrado por el usuario")
                break
            
            elif opcion == '1':
                numero = input("Número de cuenta: ")
                titular = input("Nombre del titular: ")
                saldo = float(input("Saldo inicial: "))
                cuentas[numero] = CuentaAhorro(numero, titular, saldo)
                print(f"Cuenta de ahorro creada exitosamente")
            
            elif opcion == '2':
                numero = input("Número de cuenta: ")
                titular = input("Nombre del titular: ")
                saldo = float(input("Saldo inicial: "))
                limite = float(input("Límite de sobregiro: "))
                cuentas[numero] = CuentaCorriente(numero, titular, saldo, limite)
                print(f"Cuenta corriente creada exitosamente")
            
            elif opcion == '3':
                numero = input("Número de cuenta: ")
                titular = input("Nombre del titular: ")
                saldo = float(input("Saldo inicial: "))
                rendimiento = float(input("Rendimiento anual (ej. 0.085 para 8.5%): "))
                cuentas[numero] = CuentaInversion(numero, titular, saldo, rendimiento)
                print(f"Cuenta de inversión creada exitosamente")
            
            elif opcion == '4':
                numero = input("Número de cuenta: ")
                if numero in cuentas:
                    monto = float(input("Monto a depositar: "))
                    cuentas[numero].depositar(monto)
                    print(f"Depósito realizado. Nuevo saldo: ${cuentas[numero].saldo:,.2f}")
                else:
                    print("Cuenta no encontrada")
            
            elif opcion == '5':
                numero = input("Número de cuenta: ")
                if numero in cuentas:
                    monto = float(input("Monto a retirar: "))
                    if cuentas[numero].retirar(monto):
                        print(f"Retiro exitoso. Nuevo saldo: ${cuentas[numero].saldo:,.2f}")
                    else:
                        print("Retiro fallido: Fondos insuficientes")
                else:
                    print("Cuenta no encontrada")
            
            elif opcion == '6':
                origen = input("Cuenta origen: ")
                destino = input("Cuenta destino: ")
                if origen in cuentas and destino in cuentas:
                    monto = float(input("Monto a transferir: "))
                    cuentas[origen] + (cuentas[destino], monto)
                else:
                    print("Una o ambas cuentas no encontradas")
            
            elif opcion == '7':
                cuenta1 = input("Primera cuenta: ")
                cuenta2 = input("Segunda cuenta: ")
                if cuenta1 in cuentas and cuenta2 in cuentas:
                    if cuentas[cuenta1] > cuentas[cuenta2]:
                        print(f"La cuenta {cuenta1} tiene mayor saldo (${cuentas[cuenta1].saldo:,.2f})")
                    elif cuentas[cuenta1] < cuentas[cuenta2]:
                        print(f"La cuenta {cuenta2} tiene mayor saldo (${cuentas[cuenta2].saldo:,.2f})")
                    else:
                        print(f"Ambas cuentas tienen el mismo saldo (${cuentas[cuenta1].saldo:,.2f})")
                else:
                    print("Una o ambas cuentas no encontradas")
            
            elif opcion == '8':
                print("\n" + "="*70)
                print("ESTADO DE TODAS LAS CUENTAS".center(70))
                print("="*70)
                for cuenta in cuentas.values():
                    print(cuenta)
                print("="*70)
            
            elif opcion == '9':
                procesar_cuentas(list(cuentas.values()))
            
            elif opcion == '10':
                numero = input("Número de cuenta: ")
                if numero in cuentas:
                    print(f"\n--- Historial de {numero} ---")
                    for transaccion in cuentas[numero]._transacciones:
                        print(f"  • {transaccion}")
                else:
                    print("Cuenta no encontrada")
            
            elif opcion == '11':
                numero = input("Número de cuenta: ")
                if numero in cuentas and isinstance(cuentas[numero], CuentaInversion):
                    simbolo = input("Símbolo de la acción (ej. AAPL): ")
                    cantidad = int(input("Cantidad de acciones: "))
                    precio = float(input("Precio por acción: "))
                    if cuentas[numero].agregar_accion(simbolo, cantidad, precio):
                        print(f"Compra exitosa de {cantidad} acciones de {simbolo}")
                    else:
                        print("Fondos insuficientes")
                else:
                    print("Cuenta no encontrada o no es de inversión")
            
            else:
                print("Opción no válida")
        
        except ValueError as e:
            print(f"Error: Ingrese un valor numérico válido")
        except Exception as e:
            print(f"Error inesperado: {str(e)}")
            logging.error(f"Error en el sistema: {str(e)}")


if __name__ == "__main__":
    main()