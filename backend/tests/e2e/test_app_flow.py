import re
from playwright.sync_api import Page, expect

def test_inference_e2e(page: Page, api_server):
    """
    Verifies the full user journey:
    1. Load page
    2. Inputs are pre-filled (or fill them)
    3. Click Predict
    4. See Result
    """
    # 1. Load Page
    page.goto(api_server)
    expect(page).to_have_title("Neural Network Inference")
    
    # 2. Check inputs exist (we used ids f1...f10)
    expect(page.locator("#f1")).to_be_visible()
    
    # Let's modify one value to be sure
    page.fill("#f1", "0.99")
    
    # 3. Predict
    with page.expect_response("**/predict") as response_info:
        page.click("#predict-btn")
        
    # Check API response was OK
    response = response_info.value
    assert response.ok
    
    # 4. Result UI
    # The result card should appear
    result_card = page.locator("#result-card")
    expect(result_card).to_be_visible()
    
    # Check content
    raw_score = page.locator("#raw-score")
    expect(raw_score).not_to_be_empty()
    
    # Badge should be visible
    expect(page.locator("#prediction-badge")).to_be_visible()
