#include <iostream>
#include <iomanip>
#include <ios>
using namespace std;

/*
Currency Converter

One of the best ways to revise basic concepts is to build a simple Currency Converter tool.
We have to do is take input of the currency required and display the other currency by multiplying or dividing it with exchange rates accordingly.
It is a very simple C++ project for beginners.
There also needs to be a way to customize the currencies from some sort of menu or dropdown.
A converter should have some validation to ensure that the conversion works only on numeric data.
An error should be displayed for invalid data accordingly.

One addition that the project demands are the value of the currency for conversion.
Data for the conversion can be fetched from an external file.
A static file is easy but you can improve it in the future.
You can fetch data from the Internet, which will give a more accurate result, but it you need to know networking concepts.
*/


/*
dolar (USD),
euro(EUR),
Japanese  yen (JPY),
Pound sterling(GBP)
Canadian Dollar (CAD),
swiss franc (CHF)
*/
double convertLeutoUSD(){
    double number;
    cout << "Choose your amount to change: ";
    cin >> number;
    number = number * 0.2182;
    cout << "You will receive: " << number << endl;
}

double convertUSDtoEUR(){
    double number;
    cout << "Choose your amount to change: ";
    cin >> number;
    number = number * 0.94;
    cout << "You will receive: " << number << endl;
}

void menu(){
    cout << "----------Currency Converter----------" << "\n\n";
    cout << "--------------Thank you!--------------" << endl;
    cout << setw(30) << "1. Convert USD to EUR" << endl;
    cout << setw(30) << "2. Convert Leu to USD" << endl;
    cout << setw(30) << "3. Exit              " << endl;
    cout << "--------------------------------------" << endl;

    int op;
    cout << "Your choice: ";
    cin >> op;
    string str;
    switch(op){
    case 1:
        convertLeutoUSD();
        cout << "Do you want to do another operation? (y/n)";
        cin >> str;
        if(str == "y"){
            menu();
        }
        else{
            cout << "\n------------Have a nice day!-------------" << endl;
        }
        break;
    case 2:
        convertUSDtoEUR();
        cout << "Do you want to do another operation? (y/n)";
        cin >> str;
        if(str == "y"){
            menu();
        }
        else{
            cout << "\n-----------Have a nice day!------------" << endl;
        }
        break;
    default:
        cout << "----------Thank you!----------";

    }
}


int main()
{
    menu();

    return 0;
}
