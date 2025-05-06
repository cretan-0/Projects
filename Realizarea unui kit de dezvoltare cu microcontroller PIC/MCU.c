#include "MCU.h"
#include "Standard_Types.h"
#include "pic18f8722.h"
void MCU_Init(void)
{
 static boolean MCU_InitStatus = FALSE; // Variabila utilizata pentru preventia dublei initializari a
modulului.

 if (MCU_InitStatus == FALSE) //Daca acest modul nu este initializat, se va face initializarea
microcontrollerului cu frecventa corespunzatoare.
 {
 // Se seteaza frecventa microcontrollerului la 40 MHz.
 #pragma config OSC = HSPLL // HS oscillator, PLL enabled (Clock Frequency = 4 x FOSC1).

 MCU_InitStatus = TRUE; // Modulul MCU a fost initi
 }
}