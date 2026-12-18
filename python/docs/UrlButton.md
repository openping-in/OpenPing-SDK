# UrlButton


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] [default to 'URL']
**text** | **str** |  | 
**url** | **str** |  | 
**example** | **str** |  | [optional] 

## Example

```python
from openping.models.url_button import UrlButton

# TODO update the JSON string below
json = "{}"
# create an instance of UrlButton from a JSON string
url_button_instance = UrlButton.from_json(json)
# print the JSON string representation of the object
print(UrlButton.to_json())

# convert the object into a dict
url_button_dict = url_button_instance.to_dict()
# create an instance of UrlButton from a dict
url_button_from_dict = UrlButton.from_dict(url_button_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


