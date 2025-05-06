#ifndef STANDARD_TYPES_H /* directivă de protecție împotriva dublării includerii fișierelor */
#define STANDARD_TYPES_H /* Dacă este definită este în regulă - nu mai trebuie inclusă din nou */
#define FALSE (0) /*Definirea stării "FALSE", parantezele sunt folosite pentru a se evita probleme legate de
prioritățiile operatorilor*/
#define TRUE (1) /*Definirea stării "TRUE"*/
#define NULL_PTR (void *)0 /* Null pointer */
typedef unsigned char boolean; /* TRUE sau FALSE */
typedef signed char sint8; /* Definirea intervalului (signed int pe 8 de biți): -128 ... +127 */
typedef unsigned char uint8; /* Definirea intervalului (unsigned int pe 8 de biți): 0 ... 255 */
typedef volatile signed char vsint8;
typedef volatile unsigned char vuint8;
typedef signed short sint16; /* Definirea intervalului (short int pe 16 de biți): -32768 ... +32767 */
typedef unsigned short uint16; /* Definirea intervalului (unsigned int pe 16 de biți): 0 ... 65535 */
typedef volatile signed short vsint16;
typedef volatile unsigned short vuint16;
typedef signed int sint32; /* Definirea intervalului (signed int pe 32 de biți): -2147483648 ... +2147483647 */
typedef unsigned int uint32; /* Definirea intervalului (unsigned int pe 32 de biți): 0 ... 4294967295 */
typedef volatile signed int vsint32;
typedef volatile unsigned int vuint32;
typedef signed long long sint64; /* Definirea intervalului (signed int pe 64 de biți): -9223372036854775808 ...
9223372036854775807 */
typedef unsigned long long uint64; /*Definirea intervalului (unsigned int pe 64 de biți): 0 ...
18446744073709551615*/
typedef volatile signed long long vsint64;
typedef volatile unsigned long long vuint64;
typedef enum
{
BIT_MASK0 = 0x01, BIT_MASK1 = 0x02, BIT_MASK2 = 0x04, BIT_MASK3 = 0x08,
BIT_MASK4 = 0x10, BIT_MASK5 = 0x20, BIT_MASK6 = 0x40, BIT_MASK7 = 0x80
}Byte_MaskType;
#endif