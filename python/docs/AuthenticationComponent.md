# AuthenticationComponent

Meta generates authentication text; businesses supply OTP delivery options and optional fixed-copy flags.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**otp_type** | **str** |  | [optional] [default to 'COPY_CODE']
**button_text** | **str** |  | [optional] 
**autofill_text** | **str** |  | [optional] 
**add_security_recommendation** | **bool** |  | [optional] [default to False]
**code_expiration_minutes** | **int** |  | [optional] 
**supported_apps** | [**List[SupportedApp]**](SupportedApp.md) |  | [optional] [default to []]
**zero_tap_terms_accepted** | **bool** |  | [optional] [default to False]

## Example

```python
from openping.models.authentication_component import AuthenticationComponent

# TODO update the JSON string below
json = "{}"
# create an instance of AuthenticationComponent from a JSON string
authentication_component_instance = AuthenticationComponent.from_json(json)
# print the JSON string representation of the object
print(AuthenticationComponent.to_json())

# convert the object into a dict
authentication_component_dict = authentication_component_instance.to_dict()
# create an instance of AuthenticationComponent from a dict
authentication_component_from_dict = AuthenticationComponent.from_dict(authentication_component_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


