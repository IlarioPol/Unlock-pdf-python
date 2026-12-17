import os
import glob
from pypdf import PdfReader, PdfWriter

def rimuovi_password_da_pdf(file_input, password, cartella_output="PDF_Sbloccati"):
    """
    Decifra un PDF protetto da password e lo salva in una nuova cartella 
    senza protezione.
    """
    # ... [Funzione interna rimane la stessa]
    # Crea la cartella di output se non esiste
    os.makedirs(cartella_output, exist_ok=True)
    
    # Costruisce il percorso del file di output
    nome_base = os.path.basename(file_input)
    nome_senza_ext = os.path.splitext(nome_base)[0]
    file_output = os.path.join(cartella_output, f"{nome_senza_ext}_SBLOCCATO.pdf")

    print(f"--- Tentativo di sbloccare: {nome_base} ---")

    try:
        reader = PdfReader(file_input)
        
        if not reader.is_encrypted:
            print("  File già sbloccato. Nessuna azione necessaria.")
            return

        # Tentativo di decrittazione
        if reader.decrypt(password):
            writer = PdfWriter()
            
            # Copia tutte le pagine (ora decifrate) nel nuovo oggetto Writer
            for page in reader.pages:
                writer.add_page(page)
            
            # Scrivi il nuovo file senza password
            with open(file_output, "wb") as output_file:
                writer.write(output_file)
            
            print(f"  ✅ SUCCESSO: Salvato il file sbloccato in: {file_output}")
        else:
            print("  ❌ ERRORE: La password fornita non è corretta per questo file.")

    except FileNotFoundError:
        print(f"  ❌ ERRORE: File non trovato: {file_input}")
    except Exception as e:
        print(f"  ❌ Si è verificato un errore inaspettato durante l'elaborazione: {e}")


# =================================================================
# ESECUZIONE AUTOMATICA (MODIFICATA)
# =================================================================

if __name__ == "__main__":
    
    # 1. DEFINISCI LA TUA PASSWORD QUI
    PASSWORD_MASTER = "ai_07" 

    # CONTROLLO DI SICUREZZA
    if PASSWORD_MASTER == "La_Tua_Vera_Password_Qui":
        print("\nATTENZIONE: Devi sostituire 'La_Tua_Vera_Password_Qui' con la password reale!")
    else:
        # 2. CERCA AUTOMATICAMENTE TUTTI I PDF NELLA CARTELLA CORRENTE
        # glob.glob('*.pdf') trova tutti i file con estensione .pdf
        file_da_elaborare = glob.glob('*.pdf')
        
        if not file_da_elaborare:
            print("\nNessun file PDF trovato nella cartella corrente. Assicurati che siano presenti.")
        else:
            print(f"\n✅ Trovati {len(file_da_elaborare)} file PDF da elaborare.")
            
            for f in file_da_elaborare:
                # Evita di rielaborare i file che hanno già l'indicatore di output
                if "_SBLOCCATO.pdf" not in f:
                    rimuovi_password_da_pdf(f, PASSWORD_MASTER)
                else:
                    print(f"--- Saltato: {f} (Sembra essere un file di output). ---")

            print("\nProcesso completato.")