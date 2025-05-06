/*
Descriere Proiect

Proiectul constă în realizarea unui kit de dezvoltare bazat pe microcontrollerul PIC18F8722,
destinat aplicațiilor educaționale. Scopul principal este familiarizarea utilizatorilor cu
concepte fundamentale din programarea embedded, precum:
  - lucrul cu pini digitali,
  - inițializarea perifericelor,
  - gestionarea semnalelor logice de intrare/ieșire.

Funcționalități implementate:

- Inițializarea microcontrollerului la o frecvență de 40 MHz.
- Configurarea porturilor și pinilor microcontrollerului:
    - Setarea pinilor pentru LED-uri ca ieșiri digitale.
    - Configurarea pinilor pentru comutatoare ca intrări digitale.
    - Pinul RA0 configurat ca intrare analogică pentru conectarea unui potențiometru.
- Definirea unor tipuri de date standard (ex: uint8, boolean, etc.)
  pentru portabilitate și claritate în cod.
- Funcționalitate de citire și scriere a stărilor logice pe pini digitali (DIO - Digital Input/Output).

Fișiere sursă importante:

- Standard_Types.h
    Definirea tipurilor de date standard și a constantelor logice (TRUE, FALSE, NULL_PTR).

- MCU.c / MCU.h
    Inițializarea ceasului intern al microcontrollerului.

- PORT.c / PORT.h
    Configurarea porturilor și pinilor pentru funcționalitate digitală/analogică.

- main.c
    Codul principal al aplicației, configurațiile microcontrollerului și
    funcțiile de interfațare cu pinii digitali.
*/
