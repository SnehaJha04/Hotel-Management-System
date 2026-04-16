#include <iostream>
#include <fstream>
#include <regex>
#include <string>
using namespace std;

bool isAlpha(string s) {
    return regex_match(s, regex("[A-Za-z]+"));
}

bool isEmail(string s) {
    return regex_match(s, regex("^[a-zA-Z0-9._%+-]+@gmail\\.com$"));
}

bool isMobile(string s) {
    return regex_match(s, regex("^\\d{10}$"));
}

bool isNumber(string s) {
    return regex_match(s, regex("^\\d+$"));
}

int main(int argc, char* argv[]) {

    if (argc < 8) {
        cout << "Invalid input";
        return 1;
    }

    string name = argv[1];
    string state = argv[2];
    string email = argv[3];
    string mobile = argv[4];
    string persons = argv[5];
    string room_type = argv[6];
    string room_no = argv[7];

    // ===== VALIDATION =====
    if (!isAlpha(name)) {
        cout << "Invalid Name";
        return 1;
    }

    if (!isAlpha(state)) {
        cout << "Invalid State";
        return 1;
    }

    if (!isEmail(email)) {
        cout << "Invalid Email";
        return 1;
    }

    if (!isMobile(mobile)) {
        cout << "Invalid Mobile";
        return 1;
    }

    if (!isNumber(persons) || stoi(persons) <= 0) {
        cout << "Invalid Persons";
        return 1;
    }

    if (!isNumber(room_no)) {
        cout << "Invalid Room Number";
        return 1;
    }

    // ===== SAVE TO JSON =====
    ofstream file("hotel.json", ios::app);

    file << "{"
         << "\"Name\":\"" << name << "\","
         << "\"State\":\"" << state << "\","
         << "\"Email\":\"" << email << "\","
         << "\"Mobile\":\"" << mobile << "\","
         << "\"Persons\":\"" << persons << "\","
         << "\"Room Type\":\"" << room_type << "\","
         << "\"Room No\":\"" << room_no << "\""
         << "}\n";

    file.close();

    cout << "Success";
    return 0;
}