import asyncio
import time
from googletrans import Translator, LANGUAGES

def TransLate(str_text, lang):
    async def _trans():
        async with Translator() as t:
            res = await t.translate(str_text, dest=lang)
            return res.text
    return asyncio.run(_trans())

def LangDetect(txt):
    async def _detect():
        async with Translator() as t:
            res = await t.detect(txt)
            return res.lang, res.confidence
    return asyncio.run(_detect())

def CodeLang(lang):
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    return "Error"

async def async_process(sentence, target_lang, t):
    await t.detect(sentence)
    res = await t.translate(sentence, dest=target_lang)
    return res.text

async def main_async(txt_list, target_lang):
    async with Translator() as t:
        tasks = [async_process(s, target_lang, t) for s in txt_list]
        return await asyncio.gather(*tasks)

def run_demonstration(filename, target_language):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
            TxtList = [s.strip() for s in content.split('.') if s.strip()]

        print(f"Кількість речень: {len(TxtList)}\n" + "-" * 30)
        print("Початок синхронного перекладу: ")
        start_sync = time.perf_counter()
        sync_translations = []
        for sentence in TxtList:
            LangDetect(sentence)
            res = TransLate(sentence, target_language)
            sync_translations.append(res)
        end_sync = time.perf_counter()
        
        sync_text = ". ".join(sync_translations)
        if sync_text and not sync_text.endswith('.'):
            sync_text += "."
            
        print(f"Синхронний час: {end_sync - start_sync:.2f} сек.")
        print("Синхронний переклад:\n" + sync_text)
        print("-" * 30)

        print("Початок асинхронного перекладу: ")
        start_async = time.perf_counter()
        async_translations = asyncio.run(main_async(TxtList, target_language))
        end_async = time.perf_counter()
        
        async_text = ". ".join(async_translations)
        if async_text and not async_text.endswith('.'):
            async_text += "."

        print(f"Асинхронний час: {end_async - start_async:.2f} сек.")
        print("Асинхронний переклад:\n" + async_text)

    except Exception as e:
        print(f"Помилка: {e}")

if __name__ == "__main__":
    FILE_NAME = "Steve_Jobs.txt" 
    TARGET = "en"
    run_demonstration(FILE_NAME, TARGET)