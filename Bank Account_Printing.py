#Actor print("Brahnavan")
from Bank_Account_Printing import Bank_Account
List_of_documents = []
for i in range(2):
    passport1 = input("What is your passport")
    drivers_license1 = input("What is your drivers license")
    EU_identity_card1 = input("What is your EU identity card?")
    utility_bill1 = input("What is your utility bill?")
    telephone_bill1 = input("What is your telephone bill?")
    council_tax_bill1 = input("What is your council tax bill?")
    mortgage_statement1 = input("What is your mortgate statement?")
    tenancy_agreement_1 = input("What is your tenancy agreement?")

    Documents = Bank_Account(passport1,drivers_license1,EU_identity_card1,utility_bill1,telephone_bill1,council_tax_bill1,mortgage_statement1,tenancy_agreement1)
    Documents.print_details()
    List_of_documents.append(Documents)
print(List_of_documents)