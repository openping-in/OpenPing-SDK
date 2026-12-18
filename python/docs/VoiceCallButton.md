# VoiceCallButton

Starts a WhatsApp call to the business. Needs the Calling API enabled.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] [default to 'VOICE_CALL']
**text** | **str** |  | 

## Example

```python
from openping.models.voice_call_button import VoiceCallButton

# TODO update the JSON string below
json = "{}"
# create an instance of VoiceCallButton from a JSON string
voice_call_button_instance = VoiceCallButton.from_json(json)
# print the JSON string representation of the object
print(VoiceCallButton.to_json())

# convert the object into a dict
voice_call_button_dict = voice_call_button_instance.to_dict()
# create an instance of VoiceCallButton from a dict
voice_call_button_from_dict = VoiceCallButton.from_dict(voice_call_button_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


