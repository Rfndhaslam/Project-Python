import requests #Library yang berfungsi untuk scraping dengan mengirimkan http request kepada server penyimpan data pada website
import pandas as pd #Library yang berfungsi untuk mengolah data 
#import matplotlib.pyplot as plt
import plotly.express as px #Library yang berfungsi untuk membuat graph

#Function untuk mengambil parameter yang berisikan informasi produk di tiap - tiap page pada website
def ambil_params():
    params = []
    n = int(input("Scraping hingga page       : "))
    for i in range(1, n+1):
        param = (f"device=desktop&navsource=&ob=23&page={i}&q={nprod}&related=true&rows=60&safe_search=false&scheme=https&shipping=&source=search&srp_component_id=02.01.00.00&srp_page_id=&srp_page_title=&st=product&start={(i-1)*60}&topads_bucket=true&unique_id=d0347de6f479dd23943a2eec574370e5&user_addressId=193795096&user_cityId=148&user_districtId=1650&user_id=69263584&user_lat=-6.976136&user_long=107.635111&user_postCode=40287&user_warehouseId=0&variants=")#.format(i, nprod, (i-1)*60)
        params.append(param)
    return params
    
#Function untuk melakukan scraping data terhadap paramater yang sudah diambil dan disimpan di array params yang berupa list
def scraping_data(param3):
    payload = [{ #Payload merupakan muatan API yang berisikan informasi penting yang dibutuhkan oleh server, untuk menghasilkan respon bagi para user
        "operationName" : "SearchProductQueryV4",
        "variables" : {
            "params" : param3
        },
        "query" : ("query SearchProductQueryV4($params: String!) {\n  ace_search_product_v4(params: $params)" 
                   "{\n    header {\n      totalData\n      totalDataText\n      processTime\n      responseCode\n"      
                   "errorMessage\n      additionalParams\n      keywordProcess\n      componentId\n      __typename\n    }\n"    
                   "data {\n      banner {\n        position\n        text\n        imageUrl\n        url\n        componentId\n"        
                   "trackingOption\n        __typename\n      }\n      backendFilters\n      isQuerySafe\n      ticker {\n        text\n"        
                   "query\n        typeId\n        componentId\n        trackingOption\n        __typename\n      }\n      redirection {\n"        
                   "redirectUrl\n        departmentId\n        __typename\n      }\n      related {\n        position\n        trackingOption\n"        
                   "relatedKeyword\n        otherRelated {\n          keyword\n          url\n          product {\n            id\n            name\n"            
                   "price\n            imageUrl\n            rating\n            countReview\n            url\n            priceStr\n            wishlist\n"            
                   "shop {\n              city\n              isOfficial\n              isPowerBadge\n              __typename\n            }\n"            
                   "ads {\n              adsId: id\n              productClickUrl\n              productWishlistUrl\n              shopClickUrl\n"              
                   "productViewUrl\n              __typename\n            }\n            badges {\n              title\n              imageUrl\n"              
                   "show\n              __typename\n            }\n            ratingAverage\n            labelGroups {\n              position\n"              
                   "type\n              title\n              url\n              __typename\n            }\n            componentId\n            __typename\n          }\n"          
                   "componentId\n          __typename\n        }\n        __typename\n      }\n      suggestion {\n        currentKeyword\n        suggestion\n"        
                   "suggestionCount\n        instead\n        insteadCount\n        query\n        text\n        componentId\n        trackingOption\n"        
                   "__typename\n      }\n      products {\n        id\n        name\n        ads {\n          adsId: id\n          productClickUrl\n"          
                   "productWishlistUrl\n          productViewUrl\n          __typename\n        }\n        badges {\n          title\n          imageUrl\n"          
                   "show\n          __typename\n        }\n        category: departmentId\n        categoryBreadcrumb\n        categoryId\n        categoryName\n"        
                   "countReview\n        customVideoURL\n        discountPercentage\n        gaKey\n        imageUrl\n        labelGroups {\n          position\n"          
                   "title\n          type\n          url\n          __typename\n        }\n        originalPrice\n        price\n        priceRange\n        rating\n"        
                   "ratingAverage\n        shop {\n          shopId: id\n          name\n          url\n          city\n          isOfficial\n          isPowerBadge\n"          
                   "__typename\n        }\n        url\n        wishlist\n        sourceEngine: source_engine\n        __typename\n      }\n      violation {\n"        
                   "headerText\n        descriptionText\n        imageURL\n        ctaURL\n        ctaApplink\n        buttonText\n        buttonType\n"        
                   "__typename\n      }\n      __typename\n    }\n    __typename\n  }\n}\n")
    }]

    req = requests.post(url, json = payload).json()
    baris = req[0]['data']['ace_search_product_v4']['data']['products']
    return baris 

#Function untuk menyimpan data hasil scraping ke dalam bentuk format csv atau excel
def simpan_data():
    if tanya == 'csv':
        df.to_csv(f'Hasilscrape_{nprod}_tokped.csv', index = False)
        print('\n### Data berhasil disimpan ke dalam format csv ###')
        
    elif tanya == 'excel':
        df.to_excel(f'Hasilscrape_{nprod}_tokped.xlsx', index = False) 
        print('\n### Data berhasil disimpan ke dalam format excel ###')

#Function untuk mengubah atau mengkonversikan data yang telah disimpan ke dalam format csv atau excel menjadi bentuk graph
def convert_to_graph():
    if ubah == tanya:
        if tanya == 'csv':
            print("\n========================================================== MODE URUT ============================================================\n")
            print("[A/a] untuk Ascending\n"
                  "[D/d] untuk Descending\n")
            murut = input("Mode urut [A/D] : ")
            if murut == 'D' or murut == 'd':
                df = pd.read_csv(f'Hasilscrape_{nprod}_tokped.csv')
                fig = px.bar(df.drop_duplicates(subset = ['Nama_Produk']), x = 'Nama_Produk', y = (f'{graph}'), orientation = 'v', 
                                title = (f'Grafik {graph} Hasil All Data Scrape Produk {nprod} Tokopedia'), color = (f'{graph}'), text_auto = True)
                fig.update_layout(barmode = 'stack', xaxis = {'categoryorder': 'total descending'})
                fig.show()

            elif murut == 'A' or murut == 'a':
                df = pd.read_csv(f'Hasilscrape_{nprod}_tokped.csv')
                fig = px.bar( df.drop_duplicates(subset = ['Nama_Produk']), x = 'Nama_Produk', y = (f'{graph}'), orientation = 'v', 
                                title = (f'Grafik {graph} Hasil All Data Scrape Produk {nprod} Tokopedia'), color = (f'{graph}'), text_auto = True)
                fig.update_layout(barmode = 'stack', xaxis = {'categoryorder': 'total ascending'})
                fig.show()
        
        elif tanya == 'excel':
            print("\n========================================================== MODE URUT ============================================================\n")
            print("[A/a] untuk Ascending\n"
                  "[D/d] untuk Descending\n")
            murut = input("Mode urut [A/D] : ")
            if murut == 'D' or murut == 'd':
                df = pd.read_excel(f'Hasilscrape_{nprod}_tokped.xlsx')
                fig = px.bar(df.drop_duplicates(subset = ['Nama_Produk']), x = 'Nama_Produk', y = (f'{graph}'), orientation = 'v', 
                             title = (f'Grafik {graph} Hasil All Data Scrape Produk {nprod} Tokopedia'), color = (f'{graph}'), text_auto = True)
                fig.update_layout(barmode = 'stack', xaxis = {'categoryorder': 'total descending'})
                fig.show()

            elif murut == 'A' or murut == 'a':
                df = pd.read_excel(f'Hasilscrape_{nprod}_tokped.xlsx')
                fig = px.bar(df.drop_duplicates(subset = ['Nama_Produk']), x = 'Nama_Produk', y = (f'{graph}'), orientation = 'v', 
                             title = (f'Grafik {graph} Hasil All Data Scrape Produk {nprod} Tokopedia'), color = (f'{graph}'), text_auto=True)
                fig.update_layout(barmode = 'stack', xaxis = {'categoryorder': 'total ascending'})
                fig.show()

    else:
        print(f"\n### Data hasil scraping produk {nprod} dalam format {ubah} tidak ditemukan ###\n")

#Function untuk memproses atau mengolah data hasil scraping berdasarkan produk dengan harga termahal
def processing_datahargamhl():
    df_harga = (df[['Nama_Toko', 'Nama_Produk', 'Harga_Ori', 'Diskon', 'Harga_Diskon', 'Rating']]
                .drop_duplicates(subset = ['Nama_Produk'],keep='first').drop_duplicates(subset = ['Harga_Ori'],keep='first')
                .drop_duplicates(subset = ['Harga_Diskon'],keep='first').sort_values('Harga_Ori', ascending=False).head(3))
    print(df_harga)

#Function untuk memproses atau mengolah data hasil scraping berdasarkan produk dengan harga termurah
def processing_datahargamrh():
    df_harga = (df[['Nama_Toko', 'Nama_Produk', 'Harga_Ori', 'Diskon', 'Harga_Diskon', 'Rating']]
                .drop_duplicates(subset = ['Nama_Produk'],keep='first').drop_duplicates(subset = ['Harga_Ori'],keep='first')
                .drop_duplicates(subset = ['Harga_Diskon'],keep='first').sort_values('Harga_Ori', ascending=True).head(3))
    print(df_harga)

#Function untuk memproses atau mengolah data hasil scraping berdasarkan produk yang terlaris dijual
def processing_datajual():
    if tanya == 'csv':
        df = pd.read_csv(f'Hasilscrape_{nprod}_tokped.csv')
        df_laris = (df[['Nama_Toko', 'Nama_Produk', 'Terjual', 'Harga_Ori', 'Diskon', 'Harga_Diskon', 'Rating']]
                    .sort_values(['Terjual', 'Rating'], ascending=[True, False]).head(1))
        print(df_laris)

    elif tanya == 'excel':
        df = pd.read_excel(f'Hasilscrape_{nprod}_tokped.xlsx')
        df_laris = (df[['Nama_Toko', 'Nama_Produk', 'Terjual', 'Harga_Ori', 'Diskon', 'Harga_Diskon', 'Rating']]
                    .sort_values(['Terjual', 'Rating'], ascending=[True, False]).head(1))
        print(df_laris)

#Function untuk melakukan interaksi kepada user mengenai pengolahan data hasil scraping
def olah_data():
    def menu():
        print("\n1. Pengolahan Data berdasarkan 3 produk harga termahal\n"
                "2. Pengolahan Data berdasarkan 3 produk harga termurah\n"
                "3. Pengolahan Data berdasarkan produk terlaris\n")

    def opsi():
        olah = input("Masukkan pilihan [1/2/3] : ")
        if olah == "1":
                print("\n=================================================== DAFTAR 3 PRODUK TERMAHAL =====================================================\n")
                processing_datahargamhl()
                print("")

        elif olah == "2":
                print("\n=================================================== DAFTAR 3 PRODUK TERMURAH =====================================================\n")
                processing_datahargamrh()
                print("")

        elif olah == "3":
                print(f"\n=================================================== PRODUK {nprod} TERLARIS ======================================================\n")
                processing_datajual()
                print("")
                    
        else:
                print("\n### pilihan yang anda masukkan salah ###\n")   
                
    menu()
    opsi()

    tanya3 = input("Ingin melakukan pengolahan kembali? [Y/N] : ")
    while tanya3 != "N" and tanya3 != "n":
        menu()
        opsi()
        tanya3 = input("Ingin melakukan pengolahan kembali? [Y/N] : ")

    print("\n=================================================== PENGOLAHAN DATA SELESAI ======================================================\n")

if __name__ == '__main__': 
    print("")
    print("                                                     =======================                                                         ")
    print("==================================================== SCRAPING DATA TOKOPEDIA ======================================================")
    print("                                                     =======================                                                         \n")
    #print("\n================================== Program dibuat oleh : MUHAMMAD RAFINDHA ASLAM 1103213080 TK4501 ================================\n") 

    nprod = input("Masukkan kategori produk   : ")

    url = 'https://gql.tokopedia.com/graphql/SearchProductQueryV4'
    
    param2 = ambil_params()
    
    data_toko = []
    data_lokasi = []
    data_nama = []
    data_hargadiskon = []
    data_hargaori = []
    data_diskon = []
    data_terjual = []
    data_rating = []

    for i in range(0, len(param2)):
        param3 = param2[i]
        data_baris = scraping_data(param3)

        for j in range(0, len(data_baris)):
            nama_toko = data_baris[j]['shop']['name']
            lokasi_toko = data_baris[j]['shop']['city']
            nama_produk = data_baris[j]['name']
            hargadiskon = int(data_baris[j]['price'].replace('.',"").replace('Rp',""))
            if data_baris[j]['originalPrice'] != "":
                hargaori = int(data_baris[j]['originalPrice'].replace('.',"").replace('Rp',""))

            else:
                hargaori = hargadiskon
            if len(data_baris[j]['labelGroups']) > 0:
                for y in range(0, len(data_baris[j]['labelGroups'])):
                    if len(data_baris[i]['labelGroups']) > 0 and data_baris[j]['labelGroups'][y]['title'].split()[0] == 'Terjual':
                        terjual = data_baris[j]['labelGroups'][y]['title'].replace('Terjual', '')#.replace('+', '')

                    else:
                        terjual = '0'
            rating = data_baris[j]['ratingAverage']
            if data_baris[j]['discountPercentage'] > 0:
                diskon = data_baris[j]['discountPercentage']

            else:
                diskon = '-'

            data_toko.append(nama_toko)
            data_lokasi.append(lokasi_toko)
            data_nama.append(nama_produk)
            data_hargadiskon.append(hargadiskon)
            data_hargaori.append(hargaori)
            data_diskon.append(diskon)
            data_terjual.append(terjual)
            data_rating.append(rating) 

    data = {
        'Nama_Toko' : data_toko,
        'Lokasi_Toko' : data_lokasi,
        'Nama_Produk' : data_nama,
        'Harga_Ori' : data_hargaori,
        'Diskon' : data_diskon,
        'Harga_Diskon' : data_hargadiskon,
        'Terjual' : data_terjual,
        'Rating' : data_rating
    }  
 
    print("")
    print("======================================================= SCRAPING BERHASIL =========================================================")

    print("")
    print("========================================================= SCRAPED DATA ============================================================\n")
    
    #print(data)

    df = pd.DataFrame(data)

    print(df)   
    print("")

    tanya = input("Ingin menyimpan data hasil scraping dalam format [csv/excel] : ")
    simpan_data()  
    print("")

    tanya2 = input("Ingin melakukan pengolahan data hasil scraping? [Y/N] : ")
    if tanya2 == "Y" or tanya2 == "y":
        print("\n======================================================= PENGOLAHAN DATA ==========================================================")
        olah_data()

    elif tanya2 == "N" or tanya2 == 'n':
        print("")

    tanya4 = input("Ingin mengubah kedalam bentuk graph? [Y/N] : ")
    if tanya4 == "Y" or tanya4 == "y":
        print("")
        print("==================================================== CONVERT DATA TO GRAPH ======================================================")
        print("")

        ubah = input("Data hasil scraping dalam format [csv/excel] : ")
        print("\n1. Membuat graph berdasarkan Harga Original\n"
              "3. Membuat graph berdasarkan Harga Diskon\n"
              "2. Membuat graph berdasarkan Terjual\n")
              
        graph = input("Masukkan pilihan [Harga_Ori / Harga_Diskon / Terjual] : ")
        if graph != "Harga_Ori" and graph != "Terjual" and graph != "Harga_Diskon":
            print("\n### Pilihan yang anda masukkan salah ###\n")

        else:
            convert_to_graph()
        print("")

    elif tanya4 == "N" or tanya4 == "n":
        print("")

    print("======================================================= PROGRAM SELESAI =========================================================\n") 


    
