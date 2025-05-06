#ifndef PORT_H /* directivă de protecție împotriva dublării includerii fișierelor */
#define PORT_H /* Dacă este definită este în regulă - nu mai trebuie inclusă din nou */
extern void PORT_Init(void); // Functie care initializeaza pinii cu functionalitatea corespunzatoare.

typedef enum // Enumerare cu valorile binare pentru nivelele logice
{
 PORT_PIN_LOW = 0, // Valoarea 0 - logic
 PORT_PIN_HIGH = 1 // Valoarea 1 - logic
}PORT_PinValueType;
typedef enum // Enumerare cu pinii microcontrolerului PIC
{ 
 PORTA0, PORTA1, PORTA2, PORTA3, PORTA4, PORTA5, PORTA6, PORTA7,
 PORTB0, PORTB1, PORTB2, PORTB3, PORTB4, PORTB5, PORTB6, PORTB7,
 PORTC0, PORTC1, PORTC2, PORTC3, PORTC4, PORTC5, PORTC6, PORTC7,
}PORT_PinType;

#endif