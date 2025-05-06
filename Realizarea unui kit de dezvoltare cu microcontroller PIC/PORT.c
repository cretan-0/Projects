#include "PORT.h"
#include "Standard_Types.h"
#include "pic18f8722.h"
void PORT_Init(void)
{
 static boolean PORT_InitStatus = FALSE; // Variabila utilizata pentru preventia dublei initializari a
modulului.

 if (PORT_InitStatus == FALSE) // Daca modulul nu este initializat, initializeaza pinii corespunzator.
 {
 ADCON1 = 0x0F; // Portul A este setat ca port digital in loc de analogic.
 ADCON1 = 0x0E; // Pinul PORTA0 este setat ca pin analogic pentru potentiometru.
 TRISAbits.RA0 = PORT_PIN_HIGH; // Pinul PORTA0 este setat ca pin de intrare.
 // Pinii corespunzatori pentru LED-urile 1,2,3,4,5,6 vor fi setati ca pini digitali de iesire.
 TRISC = 0xE0; // Pinii PORT-ului C, RC0, RC1, RC2 sunt setati ca pini de iesire.
 TRISB &= ~0x38; // Pinii PORT-ului B, RC3, RC4, RC5 sunt setati ca pini de iesire.
 LATC= 0xF0; // Toate LED-urile PORT-ului C sunt stinse.
 LATB = 0x00; // Toate LED-urile PORT-ului B sunt stinse.

 TRISBbits.RB0=PORT_PIN_HIGH; //Comutatorul RB0 va fi setat ca pin digital de intrare
 TRISBbits.RB1 = PORT_PIN_HIGH; //Comutatorul RB1 va fi setat ca pin digital de intrare
 TRISBbits.RB2 = PORT_PIN_HIGH; //Comutatorul RB2 va fi setat ca pin digital de intrare
 PORT_InitStatus = TRUE; // Modulul PORT a fost initializat.
 }
}
