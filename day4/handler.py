import boto3

translate_client = boto3.client('translate')

def translate(event, context):
  text = event["arguments"]["text"]
  result = translate_client.translate_text(
    Text = text,
    SourceLanguageCode="ja",
    TargetLanguageCode= "en"  
  )
  return {"input": text, "output": result["TranslatedText"]}