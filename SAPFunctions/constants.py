MAX_RESPONSE_LENGTH = 500  # Global constant

QUERY_TERMS = {
  'description': ['Description', 'details', 'info'],
  'price': ['Price', 'cost', 'value'],
  'name': ['Name', 'title'],
  'stock quantity': ['Stock Quantity', 'stock', 'quantity'],
  'currency code': ['Currency code', 'currency'],
  'dimension depth': ['Dimension depth', 'depth'],
  'dimension height': ['Dimension height', 'height'],
  'dimension width': ['Dimension width', 'width'],
  'average rating': ['Average rating', 'rating'],
  'supplier name': ['Supplier Name', 'supplier'],
  'supplier id': ['Supplier Id', 'supplier'],
  'weight measure': ['weight measure', 'weight'],
  # ... other query terms and associated keywords ...
}

PROPERTY_MAPPING = {
  "average rating": "d:AverageRating",
  "name": "d:Name",
  "description": "d:Description",
  "stock quantity": "d:StockQuantity",
  "stock": "d:StockQuantity",
  "currency code": "d:CurrencyCode",
  "dimension depth": "d:DimensionDepth",
  "dimension height": "d:DimensionHeight",
  "dimension unit": "d:DimensionUnit",
  "dimension width": "d:DimensionWidth",
  "has review of current user": "d:HasReviewOfCurrentUser",
  "id": "d:Id",
  "image url": "d:ImageUrl",
  "is favorite of current user": "d:IsFavoriteOfCurrentUser",
  "last modified": "d:LastModified",
  "main category id": "d:MainCategoryId",
  "main category name": "d:MainCategoryName",
  "measure unit": "d:MeasureUnit",
  "price": "d:Price",
  "quantity unit": "d:QuantityUnit",
  "rating count": "d:RatingCount",
  "sub category id": "d:SubCategoryId",
  "sub category name": "d:SubCategoryName",
  "supplier id": "d:SupplierId",
  "supplier name": "d:SupplierName",
  "supplier": "d:SupplierName",
  "weight measure": "d:WeightMeasure",
  "weight unit": "d:WeightUnit"
}