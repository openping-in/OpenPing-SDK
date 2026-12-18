# PhoneNumberButton


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] [default to 'PHONE_NUMBER']
**text** | **str** |  | 
**phone_number** | **str** |  | 

## Example

```python
from openping.models.phone_number_button import PhoneNumberButton

# TODO update the JSON string below
json = "{}"
# create an instance of PhoneNumberButton from a JSON string
phone_number_button_instance = PhoneNumberButton.from_json(json)
# print the JSON string representation of the object
print(PhoneNumberButton.to_json())

# convert the object into a dict
phone_number_button_dict = phone_number_button_instance.to_dict()
# create an instance of PhoneNumberButton from a dict
phone_number_button_from_dict = PhoneNumberButton.from_dict(phone_number_button_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


