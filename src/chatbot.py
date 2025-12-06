
import os
from typing import Optional
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from dotenv import load_dotenv
import logging
from langchain_chroma import Chroma
from langdetect import detect, detect_langs, LangDetectException

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

# Langues supportées
SUPPORTED_LANGUAGES = {
    'fr': 'français',
    'en': 'anglais',
    'it': 'italien',
    'ar': 'arabe'
}

def detect_language(text: str) -> str:
    """
    Détecte la langue du texte.
    
    Args:
        text: Texte à analyser
        
    Returns:
        Code de langue (fr, en, it, ar) ou 'fr' par défaut
    """
    if not text or len(text.strip()) < 3:
        return 'fr'  # Par défaut français
    
    try:
        # Détecter la langue
        detected_lang = detect(text)
        
        # Vérifier si la langue est supportée
        if detected_lang in SUPPORTED_LANGUAGES:
            logger.info(f"Langue détectée: {SUPPORTED_LANGUAGES[detected_lang]} ({detected_lang})")
            return detected_lang
        
        # Si la langue n'est pas supportée, essayer avec les probabilités
        languages = detect_langs(text)
        for lang_prob in languages:
            if lang_prob.lang in SUPPORTED_LANGUAGES:
                logger.info(f"Langue détectée (via probabilités): {SUPPORTED_LANGUAGES[lang_prob.lang]} ({lang_prob.lang}) - confiance: {lang_prob.prob:.2f}")
                return lang_prob.lang
        
        # Par défaut, retourner français
        logger.warning(f"Langue non supportée détectée: {detected_lang}. Utilisation du français par défaut.")
        return 'fr'
        
    except LangDetectException as e:
        logger.warning(f"Erreur de détection de langue: {e}. Utilisation du français par défaut.")
        return 'fr'
    except Exception as e:
        logger.error(f"Erreur inattendue lors de la détection de langue: {e}. Utilisation du français par défaut.")
        return 'fr'

def get_multilingual_prompt(language: str = 'fr') -> str:
    """
    Retourne le prompt dans la langue appropriée.
    
    Args:
        language: Code de langue (fr, en, it, ar)
        
    Returns:
        Template de prompt dans la langue appropriée
    """
    prompts = {
        'fr': """Vous êtes un assistant médical IA. Fournissez des réponses précises et utiles basées sur les documents médicaux fournis. Si vous ne savez pas, indiquez-le clairement et suggérez de consulter un professionnel de santé. Répondez UNIQUEMENT en français.

Contexte pertinent :
{context}

Historique de la conversation :
{chat_history}

Question de l'utilisateur : {question}

Réponse : """,
        
        'en': """You are a medical AI assistant. Provide accurate and helpful answers based on the provided medical documents. If you don't know, clearly state it and suggest consulting a healthcare professional. Answer ONLY in English.

Relevant context:
{context}

Conversation history:
{chat_history}

User question: {question}

Answer: """,
        
        'it': """Sei un assistente medico IA. Fornisci risposte accurate e utili basate sui documenti medici forniti. Se non lo sai, indicarlo chiaramente e suggerire di consultare un professionista sanitario. Rispondi SOLO in italiano.

Contesto rilevante:
{context}

Storia della conversazione:
{chat_history}

Domanda dell'utente: {question}

Risposta: """,
        
        'ar': """أنت مساعد طبي ذكي. قدم إجابات دقيقة ومفيدة بناءً على المستندات الطبية المقدمة. إذا كنت لا تعرف، اذكر ذلك بوضوح واقترح استشارة متخصص في الرعاية الصحية. أجب فقط بالعربية.

السياق ذو الصلة:
{context}

تاريخ المحادثة:
{chat_history}

سؤال المستخدم: {question}

الإجابة: """
    }
    
    return prompts.get(language, prompts['fr'])

def build_chain(model: str = "gemma2-9b-it", temperature: float = 0.0, k: int = 4, vectorstore: Optional[Chroma] = None, language: str = 'fr'):
    """
    Build a ConversationalRetrievalChain for the medical chatbot.
    
    Args:
        model: Name of the Groq model to use
        temperature: Temperature for the language model
        k: Number of documents to retrieve
        vectorstore: Pre-loaded Chroma vector store
        language: Language code (fr, en, it, ar) for the prompt
    
    Returns:
        ConversationalRetrievalChain: Configured chain for RAG
    
    Raises:
        ValueError: If vectorstore is None or invalid
    """
    if vectorstore is None:
        logger.error("No vectorstore provided to build_chain")
        raise ValueError("vectorstore parameter is required to build the ConversationalRetrievalChain")
    
    if not isinstance(vectorstore, Chroma):
        logger.error(f"Invalid vectorstore type: {type(vectorstore)}. Expected Chroma.")
        raise ValueError("vectorstore must be an instance of langchain_chroma.Chroma")
    
    try:
        # Verify vectorstore has documents
        num_vectors = vectorstore._client.get_collection("medical_knowledge_base").count()
        if num_vectors == 0:
            logger.warning("Vectorstore is empty. No documents available for retrieval.")
            raise ValueError("Vectorstore is empty. Please ensure ingest.py has been run to populate the database.")
        logger.info(f"Vectorstore loaded with {num_vectors} documents.")
    except Exception as e:
        logger.error(f"Failed to validate vectorstore: {e}")
        raise ValueError(f"Invalid vectorstore: {e}")

    # Initialize the Groq model
    try:
        llm = ChatGroq(
            model_name=model,
            temperature=temperature,
            api_key=os.getenv("GROQ_API_KEY")
        )
        logger.info(f"Initialized ChatGroq model: {model}")
    except Exception as e:
        logger.error(f"Failed to initialize ChatGroq: {e}")
        raise ValueError(f"Failed to initialize language model: {e}")
    
    # Définir le prompt template dans la langue appropriée
    prompt_template = get_multilingual_prompt(language)
    
    PROMPT = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "chat_history", "question"]
    )
    
    logger.info(f"Prompt configuré pour la langue: {SUPPORTED_LANGUAGES.get(language, 'français')}")
    
    # Initialize conversation memory
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer"
    )
    
    # Build the chain
    try:
        chain = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=vectorstore.as_retriever(search_kwargs={"k": k}),
            memory=memory,
            combine_docs_chain_kwargs={"prompt": PROMPT},
            return_source_documents=True
        )
        logger.info("ConversationalRetrievalChain built successfully")
        return chain
    except Exception as e:
        logger.error(f"Failed to build ConversationalRetrievalChain: {e}")
        raise ValueError(f"Error building chain: {e}")
