# ContactCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**phone** | [**PhoneNumber**](PhoneNumber.md) |  | 
**instagram_username** | **str** |  | [optional] 
**facebook_user_id** | **str** |  | [optional] 

## Example

```python
from openping.models.contact_create import ContactCreate

# TODO update the JSON string below
json = "{}"
# create an instance of ContactCreate from a JSON string
contact_create_instance = ContactCreate.from_json(json)
# print the JSON string representation of the object
print(ContactCreate.to_json())

# convert the object into a dict
contact_create_dict = contact_create_instance.to_dict()
# create an instance of ContactCreate from a dict
contact_create_from_dict = ContactCreate.from_dict(contact_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


