import asyncio
from generated.client.workshop_api_v2_client import Client
from generated.client.workshop_api_v2_client.api.products import create_product, read_products
from generated.client.workshop_api_v2_client.models.product_create import ProductCreate
from generated.client.workshop_api_v2_client.models.product import Product

async def main():
    client = Client(base_url="http://localhost:8000/api/v2")
    
    # Create a product
    new_product_data = ProductCreate(
        name="Test Product",
        description="A product created via generated client",
        price=99.99
    )
    
    try:
        # Assuming the server is running on localhost:8000
        response = await create_product.asyncio(client=client, body=new_product_data)
        if response:
            print(f"Created product: {response.name} (ID: {response.id})")
        
        # List products
        products = await read_products.asyncio(client=client)
        if products:
            print(f"Total products: {len(products)}")
            for p in products:
                print(f"- {p.name}: ${p.price}")
    except Exception as e:
        print(f"Error communicating with the API: {e}")
        print("Note: This demo expects the server to be running at http://localhost:8000")

if __name__ == "__main__":
    asyncio.run(main())
