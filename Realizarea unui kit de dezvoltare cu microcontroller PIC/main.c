// PIC18F258 Configuration Bit Settings
// 'C' source line config statements
// CONFIG1H
#pragma config OSC = HSPLL // Oscillator Selection bits (HS oscillator)
#pragma config OSCS = OFF // Oscillator System Clock Switch Enable bit (Oscillator system clock switch option is disabled (main oscillator is source))
// CONFIG2L
#pragma config PWRT = OFF // Power-up Timer Enable bit (PWRT disabled)
#pragma config BOR = OFF // Brown-out Reset Enable bit (Brown-out Reset disabled)
#pragma config BORV = 25 // Brown-out Reset Voltage bits (VBOR set to 2.5V)
// CONFIG2H
#pragma config WDT = OFF // Watchdog Timer Enable bit (WDT disabled (control is placed on the SWDTEN bit))
#pragma config WDTPS = 128 // Watchdog Timer Postscale Select bits (1:128)
// CONFIG4L
#pragma config STVR = ON // Stack Full/Underflow Reset Enable bit (Stack Full/Underflow will cause Reset)
#pragma config LVP = OFF // Low-Voltage ICSP Enable bit (Low-Voltage ICSP disabled)
// CONFIG5L
#pragma config CP0 = OFF // Code Protection bit (Block 0 (000200-001FFFh) not code protected)
#pragma config CP1 = OFF // Code Protection bit (Block 1 (002000-003FFFh) not code protected)
#pragma config CP2 = OFF // Code Protection bit (Block 2 (004000-005FFFh) not code protected)
#pragma config CP3 = OFF // Code Protection bit (Block 3 (006000-007FFFh) not code protected)
// CONFIG5H
#pragma config CPB = OFF // Boot Block Code Protection bit (Boot Block (000000-0001FFh) not code protected)
#pragma config CPD = OFF // Data EEPROM Code Protection bit (Data EEPROM not code protected)
// CONFIG6L
#pragma config WRT0 = OFF // Write Protection bit (Block 0 (000200-001FFFh) not write protected)
#pragma config WRT1 = OFF // Write Protection bit (Block 1 (002000-003FFFh) not write protected)
#pragma config WRT2 = OFF // Write Protection bit (Block 2 (004000-005FFFh) not write protected)
#pragma config WRT3 = OFF // Write Protection bit (Block 3 (006000-007FFFh) not write protected)
// CONFIG6H
#pragma config WRTC = OFF // Configuration Register Write Protection bit (Configuration registers (300000-3000FFh) not write protected)
#pragma config WRTB = OFF // Boot Block Write Protection bit (Boot Block (000000-0001FFh) not write protected)
#pragma config WRTD = OFF // Data EEPROM Write Protection bit (Data EEPROM not write protected)
// CONFIG7L
#pragma config EBTR0 = OFF // Table Read Protection bit (Block 0 (000200-001FFFh) not protected from Table Reads executed in other blocks)
#pragma config EBTR1 = OFF // Table Read Protection bit (Block 1 (002000-003FFFh) not protected from Table Reads executed in other blocks)
#pragma config EBTR2 = OFF // Table Read Protection bit (Block 2 (004000-005FFFh) not protected from Table Reads executed in other blocks)
#pragma config EBTR3 = OFF // Table Read Protection bit (Block 3 (006000-007FFFh) not protected from Table Reads executed in other blocks)
// CONFIG7H
#pragma config EBTRB = OFF // Boot Block Table Read Protection bit (Boot Block (000000-0001FFh) not protected from Table Reads executed in other blocks)
// #pragma config statements should precede project file includes.
// Use project enums instead of #define for ON and OFF.
#include "MCU.h"
#include "PORT.h"
#include "Standard_Types.h"
#include <xc.h>
#include <pic18f258.h>
#define _XTAL_FREQ 20000000 //Specificarea valorii frecventei cristalului (XTAL)
#define MAX_BITS (8) // Numarul maxim de biti al registrilor
typedef enum // Enumerare cu valorile binare pentru nivelele logice
{
 DIO_LOW = 0, // Valoarea 0 - logic
 DIO_HIGH = 1 // Valoarea 1 - logic
}DIO_PinValueType;
typedef enum // Enumerare cu pinii digitali de intrare sau de iesire
{
 DIO_IN_SW_RB0 = PORTB0, // comutatorul RB0
 DIO_IN_SW_RB1 = PORTB1, // comutatorul RB1
 DIO_IN_SW_RB2 = PORTB2, // comutatorul RB2
 DIO_OUT_LED1 = PORTC0, // LED1
 DIO_OUT_LED2 = PORTC1, // LED2
 DIO_OUT_LED3 = PORTC2, // LED3
 DIO_OUT_LED4 = PORTB3, // LED4
 DIO_OUT_LED5 = PORTB4, // LED5
 DIO_OUT_LED6 = PORTB5, // LED6
}DIO_PinIdType;
void DIO_PinWrite(DIO_PinIdType PinId, DIO_PinValueType Value); //Definire functie sciere stare
void DIO_PinRead(DIO_PinIdType PinId, DIO_PinValueType *Value); //Definire functie citire stare
void DIO_PinRead(DIO_PinIdType PinId, DIO_PinValueType *Value) //Functie care se ocupa de citirea unei
valori pentru un anumit pin specificat
{
 // Cu ajutorul PinId putem calcula portul si pinul corespunzator.
 uint8 pin = PinId % MAX_BITS;
 uint8 port = PinId / MAX_BITS;

 if (Value != NULL_PTR) // Verificam daca pointerul este valid
 {
 
 // In functie de port, citim valoarea pinului corespunzator in pointerul Value.
 switch (port)
 {
 case 0:
 *Value = (PORTA >> pin) & BIT_MASK0;
 break;
 case 1:
 *Value = (PORTB >> pin) & BIT_MASK0;
 break;
 case 2:
 *Value = (PORTC >> pin) & BIT_MASK0;
 break;
 }
}
}
void DIO_PinWrite(DIO_PinIdType PinId, DIO_PinValueType Value) //Functie care se ocupa de scrirea unei
valori pentru un anumit pin specificat
{
 // Cu ajutorul PinId putem calcula portul si pinul corespunzator.
 uint8 pin = PinId % MAX_BITS;
 uint8 port = PinId / MAX_BITS;
 switch (port) // In functie de port, setam sau resetam cu valoarea "Value" a pinului corespunzator.
 {
 case 0:
 LATA = (LATA & (~(BIT_MASK0 << pin))) | (Value << pin);
 break;
 case 1:
 LATB = (LATB & (~(BIT_MASK0 << pin))) | (Value << pin);
 break;
 case 2:
 LATC = (LATC & (~(BIT_MASK0 << pin))) | (Value << pin);
 break;
 }
}
void main() {

 MCU_Init();
 PORT_Init();
 while(TRUE)
 {

/*In aceasta sectiune se scrie codul pentru microcontroller*/

 }

}